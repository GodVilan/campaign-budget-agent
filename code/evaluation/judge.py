"""Independent LLM judge for the evaluator: one Haiku call per case (replay-cached), strict JSON schema.

Reads the question, the answer row and the case's records; returns whether the rationale supports the plan, a
contradiction quote, facts not in the row, and the records the question points at. Quotes are checked verbatim
against the question and ids against the case's records before anything is compared with the agent's records ask.
A different model from the agent grades the answer, so the grader does not share the writer's blind spots.
No key: the judge is skipped and the case is flagged; an API error degrades one case, never the run.
"""
from __future__ import annotations

import json
from concurrent.futures import ThreadPoolExecutor
from typing import Any

from agent.llm import LLM, api_key
from agent.prompts import JUDGE_SCHEMA, JUDGE_SYSTEM, JUDGE_VERSION
from config import JUDGE_MODEL
from evaluation.recompute import EvalData
from evaluation.verdicts import norm
from loaders import Request

JUDGE_BUDGET_USD = 3.0


def place(data: EvalData, scope_id: str) -> str:
    s = data.scopes.get(scope_id)
    if s is None:
        return scope_id
    where = ", ".join(x for x in (s.region, s.country, s.audience, s.language) if x)
    return f"{scope_id} ({where}; {'eligible' if s.eligible == 1 else 'not eligible'})"


def case_records(req: Request, data: EvalData) -> dict[str, str]:
    """id -> one-line description of every record in the case visible at the cutoff (what the judge may name)."""
    out: dict[str, str] = {s.scope_id: f"scope {place(data, s.scope_id)}" for s in data.by_case.get(req.case_id, [])}
    for s in data.by_case.get(req.case_id, []):
        for d in (d for d in data.dels_by_scope[s.scope_id] if d.delivery_date <= req.as_of):
            ad = data.ads[d.ad_id]
            out[d.delivery_id] = f"delivery: {d.ad_id} ({ad.ad_source}) in {place(data, s.scope_id)} on {d.delivery_date}, ${d.spend_usd:g}"
            out[d.ad_id] = f"ad ({ad.ad_source}): {(ad.ad_copy or ad.media_path)[:90]}"
            for r in data.outcomes[d.delivery_id] + data.secondaries[d.delivery_id]:
                if r.reported_on <= req.as_of:
                    what = getattr(r, "event", None) or getattr(r, "metric", "")
                    out[r.report_id] = f"report on {d.delivery_id}: {what}, reported {r.reported_on}, settles {r.settles_on}"
            for v in data.segments[d.delivery_id]:
                out[v.segment_report_id] = f"video segment of {d.delivery_id}: {v.segment_start_ms}-{v.segment_end_ms} ms"
            for lim in data.limits[(s.scope_id, d.ad_id)]:
                if lim.reported_on <= req.as_of:
                    out[lim.limit_id] = f"ad limit on {d.ad_id} in {s.scope_id}: {lim.reason[:140]}"
    return out


def payload(req: Request, row: dict[str, Any], records: dict[str, str]) -> str:
    metrics = [{"pair": f"{m['ad_variant_id']}@{m['scope']['scope_id']}", "primary": m["primary"].get("value"),
                "primary_status": m["primary"].get("status"), "secondary": m["secondary"].get("value"),
                "secondary_status": m["secondary"].get("status"), "meets_limit": m["secondary"].get("meets_limit")}
               for m in row["decision_metrics_json"]]
    answer = {"allocations": [f"{a['ad_variant_id']}@{a['scope']['scope_id']} ${a['allocation_usd']:g}" for a in row["allocations_json"]],
              "unallocated_usd": row["unallocated_budget_usd"], "metric_rows": metrics,
              "comparisons": row["comparisons_json"], "creative_recommendations": row["creative_recommendations_json"],
              "evidence": [f"{e['source_id']}: {e['detail'][:140]}" for e in row["evidence_refs_json"]],
              "rationale": row["rationale"]}
    lines = [f"{k}: {v}" for k, v in records.items()]
    return (f"QUESTION ({req.case_id}, budget ${req.budget_usd:g}, objective {req.objective}, {req.secondary_metric} "
            f"{req.secondary_operator} {req.secondary_limit_pct:g}%, as of {req.as_of}):\n{req.question}\n\n"
            f"ANSWER ROW:\n{json.dumps(answer, ensure_ascii=False)}\n\nRECORDS IN THIS CASE:\n" + "\n".join(lines))


def checked(raw: dict[str, Any], req: Request, records: dict[str, str]) -> dict[str, Any]:
    """Keep only pointed-at records whose id is in the case and whose quote is verbatim in the question."""
    question, kept, dropped = norm(req.question), [], []
    for it in raw.get("records_the_question_points_at") or []:
        ok = it.get("id") in records and len(norm(it.get("quote", ""))) >= 3 and norm(it.get("quote", "")) in question
        (kept if ok else dropped).append({"id": it.get("id"), "quote": it.get("quote")})
    return {**raw, "records_the_question_points_at": kept, "unverified_points": dropped}


def judge_case(llm: LLM, req: Request, row: dict[str, Any], data: EvalData) -> dict[str, Any]:
    records = case_records(req, data)
    params = {"model": JUDGE_MODEL, "max_tokens": 6000, "system": JUDGE_SYSTEM,
              "messages": [{"role": "user", "content": payload(req, row, records)}],
              "output_config": {"effort": "low", "format": {"type": "json_schema", "schema": JUDGE_SCHEMA}}}
    try:
        data_ = llm.cached_call(params)
        text = "".join(b.get("text", "") for b in data_.get("content") or [] if b.get("type") == "text")
        return {"version": JUDGE_VERSION, "model": JUDGE_MODEL, **checked(json.loads(text), req, records)}
    except Exception as e:  # one case degrades, the run goes on
        return {"version": JUDGE_VERSION, "model": JUDGE_MODEL, "error": f"{type(e).__name__}: {str(e)[:160]}"}


def run_judge(items: list[tuple[Request, dict[str, Any]]], data: EvalData) -> tuple[dict[str, dict[str, Any]], dict[str, Any]]:
    """case_id -> judge result (or {"skipped": reason}); and the judge's usage totals."""
    key = api_key()
    if key is None:
        return {req.case_id: {"skipped": "no API key"} for req, _ in items}, {}
    llm = LLM(key, model=JUDGE_MODEL, budget_usd=JUDGE_BUDGET_USD)
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(lambda it: judge_case(llm, it[0], it[1], data), items))
    return {req.case_id: r for (req, _), r in zip(items, results)}, llm.totals()
