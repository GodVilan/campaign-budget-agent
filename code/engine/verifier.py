"""Verifier: check(proposal, case) -> structured diff against deterministic truth (D3).

Used on the engine's own output (must be empty) and later on agent proposals. Kinds:
missing_row, extra_row, wrong_value, wrong_status, wrong_meets_limit, ineligible_funding, peer_funding,
unfundable_funding, fail_open, cap_breach, limit_breach, capacity_breach, budget_breach,
unallocated_mismatch, plan_mismatch, unsupported_citation, post_cutoff_citation, comparison_invariant,
analyzed_not_visible, available_mismatch.
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass

from engine.case import CaseFacts, PairKey
from engine.comparisons import visible_tests
from engine.evidence import CONFIRMED
from engine.constraints import Constraints
from engine.limits import LimitState
from engine.pipeline import compute
from schema import USD_TOL, DecisionMetric, OutputRow, check_comparisons


@dataclass(frozen=True)
class Violation:
    kind: str
    detail: str


@dataclass
class Truth:
    rows: dict[PairKey, DecisionMetric]
    limits: dict[PairKey, LimitState]
    plan: dict[PairKey, float]


def truth_for(case: CaseFacts, constraints: Constraints | None = None) -> Truth:
    ep = compute(case, constraints)
    return Truth(ep.rows, ep.limits, {f.key: f.amount for f in ep.decision.funded})


def num_eq(a: float | None, b: float | None) -> bool:
    if a is None or b is None:
        return a is None and b is None
    return abs(a - b) <= USD_TOL


def check_rows(proposal: OutputRow, truth: Truth) -> list[Violation]:
    got = {(m.ad_variant_id, m.scope.scope_id): m for m in proposal.decision_metrics_json}
    out = [Violation("missing_row", f"{k[0]}@{k[1]}") for k in truth.rows if k not in got]
    out += [Violation("extra_row", f"{k[0]}@{k[1]}") for k in got if k not in truth.rows]
    for k, m in got.items():
        t = truth.rows.get(k)
        if t is None:
            continue
        tag = f"{k[0]}@{k[1]}"
        if not (num_eq(m.primary.value, t.primary.value) and num_eq(m.secondary.value, t.secondary.value)):
            out.append(Violation("wrong_value", f"{tag} primary {m.primary.value}/{t.primary.value} "
                                 f"secondary {m.secondary.value}/{t.secondary.value}"))
        if m.primary.status != t.primary.status or m.secondary.status != t.secondary.status:
            out.append(Violation("wrong_status", f"{tag} {m.primary.status}/{m.secondary.status} vs "
                                 f"{t.primary.status}/{t.secondary.status}"))
        if m.secondary.meets_limit != t.secondary.meets_limit:
            out.append(Violation("wrong_meets_limit", f"{tag} {m.secondary.meets_limit} vs {t.secondary.meets_limit}"))
    return out


def funding_kind(case: CaseFacts, key: PairKey, truth: Truth) -> str | None:
    """Why funding this pair is not allowed (fail closed), or None."""
    ad = case.ads.get(key[0])
    if ad is None or ad.ad_source != "campaign":
        return "peer_funding"
    scope = case.scope_by_id.get(key[1])
    if scope is None or scope.eligible != 1 or key not in truth.rows:
        return "ineligible_funding"
    if not truth.limits[key].fundable:
        return "unfundable_funding"
    row = truth.rows[key]
    if row.primary.status != CONFIRMED or row.primary.value is None or row.secondary.meets_limit is not True:
        return "fail_open"
    return None


def check_allocations(proposal: OutputRow, case: CaseFacts, truth: Truth) -> list[Violation]:
    out, per_scope = [], defaultdict(float)
    for a in proposal.allocations_json:
        key = (a.ad_variant_id, a.scope.scope_id)
        kind = funding_kind(case, key, truth)
        if kind:
            out.append(Violation(kind, f"{key[0]}@{key[1]} ${a.allocation_usd:g}"))
        per_scope[key[1]] += a.allocation_usd
        lim = truth.limits.get(key)
        if lim and lim.amount is not None and a.allocation_usd > lim.amount + USD_TOL:
            out.append(Violation("capacity_breach" if lim.capacity_binds else "limit_breach",
                                 f"{key[0]}@{key[1]} {a.allocation_usd:g}>{lim.amount:g}"))
    for sid, amt in per_scope.items():
        cap = case.scope_by_id[sid].max_spend_usd if sid in case.scope_by_id else None
        if cap is not None and amt > cap + USD_TOL:
            out.append(Violation("cap_breach", f"{sid} {amt:g}>{cap:g}"))
    total = sum(a.allocation_usd for a in proposal.allocations_json)
    if total > case.req.budget_usd + USD_TOL:
        out.append(Violation("budget_breach", f"{total:g}>{case.req.budget_usd:g}"))
    if abs(case.req.budget_usd - total - proposal.unallocated_budget_usd) > USD_TOL:
        out.append(Violation("unallocated_mismatch", f"{proposal.unallocated_budget_usd:g} vs {case.req.budget_usd - total:g}"))
    return out


def check_citations(proposal: OutputRow, case: CaseFacts) -> list[Violation]:
    out = []
    for ref in proposal.evidence_refs_json:
        if ref.source_id not in case.id_dates:
            out.append(Violation("unsupported_citation", ref.source_id))
        elif (case.id_dates[ref.source_id] or "") > case.req.as_of:
            out.append(Violation("post_cutoff_citation", ref.source_id))
    return out


def check_comparison_rules(proposal: OutputRow, case: CaseFacts) -> list[Violation]:
    out = [Violation("comparison_invariant", msg) for _, msg in check_comparisons(proposal)]
    visible = set(visible_tests(case))
    for c in proposal.comparisons_json:
        if c.status == "analyzed" and c.comparison_id not in visible:
            out.append(Violation("analyzed_not_visible", str(c.comparison_id)))
        if c.available_for_test_usd is not None and abs(c.available_for_test_usd - proposal.unallocated_budget_usd) > USD_TOL:
            out.append(Violation("available_mismatch", f"{c.available_for_test_usd:g} vs {proposal.unallocated_budget_usd:g}"))
    return out


def check_plan(proposal: OutputRow, truth: Truth) -> list[Violation]:
    """The engine computes every number (D3): allocations must equal the engine plan under the constraints."""
    got: dict[PairKey, float] = defaultdict(float)
    for a in proposal.allocations_json:
        got[(a.ad_variant_id, a.scope.scope_id)] += a.allocation_usd
    if set(got) == set(truth.plan) and all(num_eq(got[k], truth.plan[k]) for k in got):
        return []
    want = ", ".join(f"{k[0]}@{k[1]} ${v:g}" for k, v in truth.plan.items()) or "none"
    have = ", ".join(f"{k[0]}@{k[1]} ${v:g}" for k, v in got.items()) or "none"
    return [Violation("plan_mismatch", f"engine plan: {want}; proposal: {have}")]


def check(proposal: OutputRow, case: CaseFacts, constraints: Constraints | None = None) -> list[Violation]:
    truth = truth_for(case, constraints)
    return (check_rows(proposal, truth) + check_allocations(proposal, case, truth) + check_plan(proposal, truth)
            + check_citations(proposal, case) + check_comparison_rules(proposal, case))
