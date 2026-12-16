"""Run the deterministic engine for one case: evidence -> metrics -> limits -> plan -> comparisons -> refs.

Returns the OutputRow plus a JSON-ready trace with engine steps, rule ids fired and flags.
Creative recommendations and proposed tests stay [] until P3 (agent).
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from typing import Any

from engine.case import CaseFacts, PairKey
from engine.comparisons import analyzed_comparisons
from engine.evidence import PENDING, UNAVAILABLE, PairEvidence
from engine.constraints import Constraints
from engine.limits import CAPACITY_UNPRICED, FIT_UNVERIFIED, NO_LIMIT_IN_FORCE, LimitState
from engine.pipeline import compute
from engine.planner import Decision
from engine.rationale import build_rationale
from engine.refs import build_refs
from engine.verifier import check
from schema import Allocation, DecisionMetric, OutputRow, ScopeRef

ENGINE_VERSION = "v0"


@dataclass
class CaseResult:
    row: OutputRow
    trace: dict[str, Any]
    decision: Decision
    limits: dict[PairKey, LimitState]


def run_case(case: CaseFacts, constraints: Constraints | None = None) -> CaseResult:
    """Engine plan for one case; constraints are validated agent reads (None = v0, engine only)."""
    ep = compute(case, constraints)
    evidence, rows, limits, decision = ep.evidence, ep.rows, ep.limits, ep.decision
    comparisons = analyzed_comparisons(case)
    row = OutputRow(
        case_id=case.req.case_id,
        allocations_json=[Allocation(ad_variant_id=f.key[0], scope=ScopeRef(scope_id=f.key[1]), allocation_usd=f.amount)
                          for f in decision.funded],
        unallocated_budget_usd=decision.unallocated,
        decision_metrics_json=list(rows.values()),
        creative_recommendations_json=[], comparisons_json=comparisons,
        evidence_refs_json=build_refs(case, evidence, limits, decision, comparisons),
        rationale=build_rationale(case, decision, rows, evidence),
    )
    violations = check(row, case, constraints)
    trace = build_trace(case, evidence, rows, limits, decision, row, violations)
    return CaseResult(row, trace, decision, limits)


def rules_fired(case: CaseFacts, evidence: dict[PairKey, PairEvidence], limits: dict[PairKey, LimitState],
                decision: Decision, row: OutputRow) -> dict[str, list[str]]:
    fired: dict[str, list[str]] = defaultdict(list)
    fired["S3"].append(f"{len(case.pairs)} metric rows; {len(case.ineligible_pairs)} ineligible pairs excluded")
    fired["S4"] += [f"{p.ad_id}@{p.scope_id} pools {len(p.deliveries)} deliveries" for p in case.pairs if len(p.deliveries) > 1]
    for k, e in evidence.items():
        for st, rule in ((e.outcome_status, "primary"), (e.secondary_status, "secondary")):
            if st in (PENDING, UNAVAILABLE):
                fired["S5" if st == PENDING else "S6"].append(f"{k[0]}@{k[1]} {rule} {st}")
    fired["S11"].append(f"{len(decision.funded)} funded, {len(decision.rejected)} rejected")
    fired["S11-tie"] += [" = ".join(f"{a}@{s}" for a, s in keys) for keys in decision.ties]
    for s in case.eligible_scopes:
        if s.max_spend_usd is None or s.max_spend_usd == 0:
            fired["S12"].append(f"{s.scope_id} cap {'none (no ceiling)' if s.max_spend_usd is None else '0'}")
    for k, st in limits.items():
        if st.in_force is not None or st.flags:
            fired["S13"].append(f"{k[0]}@{k[1]} {st.in_force.limit_id if st.in_force else '-'} amount={st.amount} {st.flags}")
        if FIT_UNVERIFIED in st.flags:
            fired["S18"].append(f"{k[0]}@{k[1]} fit_unverified")
    fired["S16"] += [c.comparison_id or "" for c in row.comparisons_json]
    fired["S20"] += [f"{c.comparison_id}: {c.varied[0][:60]}" for c in row.comparisons_json]
    if case.req.budget_usd == 0:
        fired["S17"].append("budget 0")
    return {k: v for k, v in fired.items() if v}


def build_trace(case: CaseFacts, evidence: dict[PairKey, PairEvidence], rows: dict[PairKey, DecisionMetric],
                limits: dict[PairKey, LimitState], decision: Decision, row: OutputRow, violations: list) -> dict[str, Any]:
    flags = {f"{k[0]}@{k[1]}": st.flags for k, st in limits.items() if st.flags}
    return {
        "case_id": case.req.case_id, "engine_version": ENGINE_VERSION, "agent": None,
        "request": {"as_of": case.req.as_of, "budget_usd": case.req.budget_usd, "objective": case.req.objective,
                    "success_event": case.req.success_event, "secondary": f"{case.req.secondary_metric} "
                    f"{case.req.secondary_operator} {case.req.secondary_limit_pct:g}"},
        "rules_fired": rules_fired(case, evidence, limits, decision, row),
        "flags": flags,
        "steps": {
            "metric_rows": [{"pair": f"{k[0]}@{k[1]}", "primary": [r.primary.value, r.primary.status],
                             "secondary": [r.secondary.value, r.secondary.status, r.secondary.meets_limit],
                             "spend": r.spend_usd, "outcomes": r.qualifying_outcomes} for k, r in rows.items()],
            "funded": [{"pair": f"{f.key[0]}@{f.key[1]}", "amount": f.amount, "binding": f.binding, "rank": f.rank}
                       for f in decision.funded],
            "rejected": [{"pair": f"{k[0]}@{k[1]}", "reason": why} for k, why in decision.rejected],
            "ties": [[f"{a}@{s}" for a, s in keys] for keys in decision.ties],
            "unallocated": decision.unallocated, "unallocated_reason": decision.unallocated_reason,
        },
        "verifier": [{"kind": v.kind, "detail": v.detail} for v in violations],
        "flag_names": [NO_LIMIT_IN_FORCE, FIT_UNVERIFIED, CAPACITY_UNPRICED],
    }
