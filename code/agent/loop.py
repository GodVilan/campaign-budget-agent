"""Agent loop for one case: investigate with read-only tools, propose via submit_plan, code verifies.

Caps per case: MAX_STEPS model calls, MAX_USD, MAX_TOKENS, MAX_SECONDS. A submission is checked by the
verifier against the engine plan recomputed under the agent's gated constraints; the diff goes back for
at most MAX_REPAIRS repairs, otherwise the engine-only plan is used with a fallback_reason. Numbers in
the final row always come from the engine; free text comes from the agent (per FIELD_OWNERS).
"""
from __future__ import annotations

import hashlib
import json
import time
from dataclasses import dataclass, field
from typing import Any

from pydantic import ValidationError

import anthropic

from agent.llm import LLM, AccountError, BudgetExceeded, Usage
from agent.prompts import PROMPT_VERSION, SYSTEM_PROMPT, tool_specs
from agent.rules import check_asks, creative_violations, drop_creative, rationale_problems
from agent.tools import CaseTools
from config import MEDIA_MODEL
from engine.case import CaseFacts, DataIndex
from engine.comparisons import analyzed_comparisons
from engine.constraints import Constraints
from engine.pipeline import EnginePlan
from engine.refs import build_refs
from engine.run import run_case
from engine.verifier import check
from schema import USD_TOL, Comparison, OutputRow

MAX_STEPS, MAX_REPAIRS = 8, 2
MAX_USD, MAX_TOKENS, MAX_SECONDS = 1.50, 600_000, 480.0
# Field ownership (LABEL_CONVENTIONS "Field owners"); "engine" = the engine-only (v0) value.
# Measurement runs set every field to the agent so each field can be scored; owners are decided offline.
FIELD_OWNERS: dict[str, str] = {"plan": "agent+gate", "comparisons": "agent+gate", "creative": "agent",
                                "evidence": "agent+gate", "rationale": "agent"}


@dataclass
class AgentTrace:
    prompt_version: str = PROMPT_VERSION
    steps: int = 0
    tool_calls: list[dict[str, Any]] = field(default_factory=list)
    proposals: list[dict[str, Any]] = field(default_factory=list)
    repairs: int = 0
    creative_rejections: int = 0
    field_dropped: list[dict[str, str]] = field(default_factory=list)
    rationale_rejections: int = 0
    rationale_unchecked: list[str] = field(default_factory=list)   # problems left after the one rationale repair
    first_pass_agreement: bool | None = None
    accepted: bool = False
    fallback_reason: str | None = None
    fallback_kind: str | None = None   # account | api | budget | agent | internal | no_key
    owners: dict[str, str] = field(default_factory=dict)
    accepted_constraints: dict[str, Any] = field(default_factory=dict)
    usage: Usage = field(default_factory=Usage)
    replayed_usage: Usage = field(default_factory=Usage)   # original usage of calls served from the replay cache
    replayed_calls: int = 0
    seconds: float = 0.0

    def as_dict(self, model: str) -> dict[str, Any]:
        d = {k: v for k, v in self.__dict__.items() if k not in ("usage", "replayed_usage")}
        return {**d, "model": model, "usage": self.usage.as_dict(), "replayed_usage": self.replayed_usage.as_dict(),
                "usd": round(self.usage.usd, 4)}


def digest(obj: Any) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True, default=str).encode()).hexdigest()[:12]


AGENT_KEYS = ("constraints", "asks", "comparisons", "creative_recommendations", "evidence_refs", "rationale")


def merged_comparisons(agent: list[Comparison], tools: CaseTools, c: Constraints, unallocated: float) -> list[Comparison]:
    """Engine analyzed entries (ids, arms) with the agent's wording; agent proposals with engine test arithmetic."""
    agent_by_id = {x.comparison_id: x for x in agent if x.status == "analyzed"}
    out = []
    for eng in analyzed_comparisons(tools.case):
        a = agent_by_id.get(eng.comparison_id)
        out.append(eng if a is None else eng.model_copy(update={"varied": a.varied or eng.varied,
                                                               "held_fixed": a.held_fixed or eng.held_fixed,
                                                               "finding": a.finding or eng.finding}))
    math = tools.test_math(c, unallocated)
    test_keys = ("estimated_cost_usd", "available_for_test_usd", "fits_budget", "fits_deadline")
    for p in (x for x in agent if x.status == "proposed"):
        data = {k: v for k, v in p.model_dump(exclude=set(test_keys)).items() if v is not None or k == "comparison_id"}
        if c.test_prices:  # S16: cost fields only when the request gives prices; values from the engine
            data.update({k: math[k] for k in ("estimated_cost_usd", "available_for_test_usd", "fits_budget")})
        if c.test_timing:  # S16: fits_deadline only when the request gives a date for the result
            data["fits_deadline"] = math["fits_deadline"]
        out.append(Comparison.model_validate(data))
    return out


def build_row(tools: CaseTools, raw: dict[str, Any], c: Constraints, ep: EnginePlan) -> OutputRow:
    """Engine-owned fields from the engine plan under the accepted constraints; agent-owned fields from the agent."""
    comps = [Comparison.model_validate(x) for x in raw.get("comparisons") or []]
    refs = build_refs(tools.case, ep.evidence, ep.limits, ep.decision, analyzed_comparisons(tools.case))
    seen = {r.source_id for r in refs}
    extra = [x for x in raw.get("evidence_refs") or [] if isinstance(x, dict) and x.get("source_id") not in seen
             and not seen.add(x.get("source_id"))]
    return OutputRow.model_validate({
        "case_id": tools.case.req.case_id,
        "allocations_json": [{"ad_variant_id": f.key[0], "scope": {"scope_id": f.key[1]}, "allocation_usd": f.amount}
                             for f in ep.decision.funded],
        "unallocated_budget_usd": ep.decision.unallocated,
        "decision_metrics_json": [r.model_dump(exclude_unset=True) for r in ep.rows.values()],
        "creative_recommendations_json": raw.get("creative_recommendations") or [],
        "comparisons_json": [x.model_dump(exclude_unset=True) for x in merged_comparisons(comps, tools, c, ep.decision.unallocated)],
        "evidence_refs_json": [r.model_dump() for r in refs] + extra,
        "rationale": raw.get("rationale") or "",
    })


def engine_ref_ids(tools: CaseTools, ep: EnginePlan) -> set[str]:
    return {r.source_id for r in build_refs(tools.case, ep.evidence, ep.limits, ep.decision, analyzed_comparisons(tools.case))}


def gate(tools: CaseTools, raw: dict[str, Any], creative_repair_used: bool = False, rationale_repair_used: bool = False
         ) -> tuple[OutputRow | None, list[str], Constraints, EnginePlan, dict[str, Any]]:
    """Verify one submission of agent-owned fields; engine-owned fields cannot be supplied (they are ignored).
    Asks must be answered; creative entries and the rationale each get one repair, after which offending creative
    entries are dropped and an ungrounded rationale is kept and flagged (rationale_unchecked)."""
    if not isinstance(raw, dict):  # malformed tool input (not a JSON object): a repairable diff, never a crash
        return None, ["schema: submit_plan input must be a JSON object with the fields you own"], Constraints(), tools.base, {}
    c, rejected, accepted, ep = tools.plan_under(raw.get("constraints"))
    diffs = [f"constraint_rejected: {r}" for r in rejected]
    accepted["ignored_fields"] = sorted(k for k in raw if k not in AGENT_KEYS)
    try:
        row = build_row(tools, raw, c, ep)
    except ValidationError as e:
        return None, diffs + [f"schema: {'.'.join(map(str, x['loc']))}: {x['msg']}" for x in e.errors()[:8]], c, ep, accepted
    ask_diffs, accepted["asks"] = check_asks(tools, [a for a in raw.get("asks") or [] if isinstance(a, dict)], row)
    violations = creative_violations(tools, row)
    if violations and creative_repair_used:
        row, accepted["creative_dropped"] = drop_creative(row, violations), [w for _, w in violations]
    elif violations:
        accepted["creative_rejected"] = [w for _, w in violations]
        diffs += [f"creative_rejected: {w}" for _, w in violations]
    problems = rationale_problems(tools, row, engine_ref_ids(tools, ep))
    if problems and rationale_repair_used:
        accepted["rationale_unchecked"] = problems
    elif problems:
        accepted["rationale_rejected"] = problems
        diffs += [f"rationale_rejected: {w}" for w in problems]
    diffs += ask_diffs + [f"{v.kind}: {v.detail}" for v in check(row, tools.case, c)]
    return (None if diffs else row), diffs, c, ep, accepted


def assemble(row: OutputRow, v0: OutputRow) -> OutputRow:
    """Apply FIELD_OWNERS: a field owned by "engine" takes the engine-only (v0) value."""
    take = {"comparisons": "comparisons_json", "creative": "creative_recommendations_json",
            "evidence": "evidence_refs_json", "rationale": "rationale"}
    update = {col: getattr(v0, col) for f, col in take.items() if FIELD_OWNERS[f] == "engine"}
    if FIELD_OWNERS["plan"] == "engine":
        update.update(allocations_json=v0.allocations_json, unallocated_budget_usd=v0.unallocated_budget_usd,
                      decision_metrics_json=v0.decision_metrics_json)
    return row.model_copy(update=update)


@dataclass
class Session:
    tools: CaseTools
    llm: LLM
    trace: AgentTrace
    v0: OutputRow
    started: float
    messages: list[dict[str, Any]] = field(default_factory=list)
    final: OutputRow | None = None

    def over_cap(self) -> str | None:
        u = self.trace.usage
        if u.usd > MAX_USD:
            return "cap:usd"
        if u.input_tokens + u.cache_read + u.cache_write + u.output_tokens > MAX_TOKENS:
            return "cap:tokens"
        return "cap:time" if time.monotonic() - self.started > MAX_SECONDS else None


def handle_submit(s: Session, block: dict[str, Any]) -> dict[str, Any]:
    raw = block.get("input")
    row, diffs, c, ep, accepted = gate(s.tools, raw if raw is not None else {}, s.trace.creative_rejections > 0,
                                       s.trace.rationale_rejections > 0)
    s.trace.creative_rejections += bool(accepted.get("creative_rejected"))
    s.trace.rationale_rejections += bool(accepted.get("rationale_rejected"))
    first = not s.trace.proposals
    s.trace.repairs += 0 if first else 1
    s.trace.proposals.append({"step": s.trace.steps, "input_digest": digest(raw), "diffs": diffs,
                              "constraints": raw.get("constraints") if isinstance(raw, dict) else None})
    if first:
        s.trace.first_pass_agreement = not diffs
    s.trace.proposals[-1].update({k: accepted.get(k) for k in ("ignored_fields", "fit_downgraded", "asks", "creative_rejected",
                                                               "creative_dropped", "rationale_rejected", "rationale_unchecked")})
    if row is not None:
        final = assemble(row, s.v0)
        post = check(final, s.tools.case, c if FIELD_OWNERS["plan"] != "engine" else None)
        if not post:
            s.final, s.trace.accepted, s.trace.accepted_constraints = final, True, accepted
            s.trace.field_dropped = [{"field": "creative_recommendations_json", "reason": r}
                                     for r in accepted.get("creative_dropped") or []]
            s.trace.rationale_unchecked = list(accepted.get("rationale_unchecked") or [])
            return {"accepted": True}
        diffs = [f"assembly: {v.kind}: {v.detail}" for v in post]
    return {"accepted": False, "diffs": diffs, "repairs_left": MAX_REPAIRS - s.trace.repairs}


def call_model(s: Session) -> dict[str, Any]:
    resp = s.llm.request(SYSTEM_PROMPT, tool_specs(), s.messages)
    s.trace.steps += 1
    model = resp.get("model") or s.llm.model
    if resp.get("replayed"):
        s.trace.replayed_calls += 1
        s.trace.replayed_usage.add(resp.get("usage") or {}, model)
    else:
        s.trace.usage.add(resp.get("usage") or {}, model)
    s.messages.append({"role": "assistant", "content": resp.get("content") or []})
    return resp


def run_tools(s: Session, uses: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], str | None]:
    """Execute every tool_use of one turn; returns the tool_result blocks and a stop reason if any."""
    results, stop = [], None
    for u in uses:
        if u["name"] == "submit_plan":
            out = handle_submit(s, u)
            if out.get("accepted"):
                stop = "accepted"
            elif out["repairs_left"] <= 0:
                stop = "repairs_exhausted"
            err = not out.get("accepted")
        else:
            out, err = s.tools.dispatch(u["name"], u.get("input") or {})
        s.trace.tool_calls.append({"step": s.trace.steps, "name": u["name"], "args": u.get("input") if u["name"] not in
                                   ("submit_plan", "draft_plan") else digest(u.get("input")),
                                   "result_digest": digest(out), "result_chars": len(json.dumps(out, default=str)), "is_error": err,
                                   **({"rejected_constraints": out.get("rejected_constraints"), "constraints": (u.get("input") or {}).get("constraints")}
                                      if u["name"] == "draft_plan" else {})})
        results.append({"type": "tool_result", "tool_use_id": u["id"], "is_error": err,
                        "content": json.dumps(out, separators=(",", ":"), ensure_ascii=False, default=str)})
    return results, stop


def drive(s: Session) -> str | None:
    """The bounded loop; returns a fallback reason or None when a plan was accepted."""
    s.messages = [{"role": "user", "content": f"Case {s.tools.case.req.case_id}: investigate with the tools and "
                   f"answer by calling submit_plan."}]
    while s.trace.steps < MAX_STEPS:
        resp = call_model(s)
        if resp.get("stop_reason") == "refusal":
            return "refusal"
        uses = [b for b in resp.get("content") or [] if b.get("type") == "tool_use"]
        if not uses:
            s.messages.append({"role": "user", "content": "Answer only by calling submit_plan."})
            continue
        results, stop = run_tools(s, uses)
        if stop == "accepted":
            return None
        if stop:
            return stop
        cap = s.over_cap()
        if cap:
            return cap
        s.messages.append({"role": "user", "content": results})
    return "step_cap"


def guarded_drive(s: Session) -> tuple[str | None, str | None]:
    """(fallback_reason, fallback_kind); one case's failure never stops the run, an account failure stops the API."""
    try:
        reason = drive(s)
        return reason, ("agent" if reason else None)
    except AccountError as e:
        return f"account: {e}", "account"
    except BudgetExceeded as e:
        return f"run_cap: {e}", "budget"
    except anthropic.APIError as e:
        return f"api: {type(e).__name__}: {str(e)[:200]}", "api"
    except Exception as e:
        return f"internal: {type(e).__name__}: {str(e)[:200]}", "internal"


def run_agent_case(case: CaseFacts, index: DataIndex, llm: LLM | None) -> tuple[OutputRow, dict[str, Any]]:
    """Agent + gate for one case; any failure falls back to the engine plan (never stops the run)."""
    v0 = run_case(case).row
    trace = AgentTrace(owners=dict(FIELD_OWNERS))
    if llm is None:
        trace.fallback_reason = "no_api_key (S18 phrase list and S20 script check stay as fail-closed fallbacks)"
        trace.fallback_kind = "no_key"
        return v0, trace.as_dict("none")
    if llm.breaker:
        trace.fallback_reason, trace.fallback_kind = f"account: breaker open ({llm.breaker})", "account"
        return v0, trace.as_dict(llm.model)
    s = Session(CaseTools(case, index, llm), llm, trace, v0, time.monotonic())
    trace.fallback_reason, trace.fallback_kind = guarded_drive(s)
    for u in s.tools.media_usage:
        trace.usage.add(u, MEDIA_MODEL)
    trace.seconds = round(time.monotonic() - s.started, 1)
    final = s.final if trace.accepted and s.final is not None else v0
    return final, trace.as_dict(llm.model)
