"""Evidence references (R15): built from engine facts only, never from free text.

Order: the request; every eligible scope (including $0 caps); each metric row's outcome and secondary
report ids; one delivery per funded pair; every in-force ad limit on an eligible pair; analyzed tests.
Foil deliveries, ads and video segments that a question singles out are added by the agent (P3).
"""
from __future__ import annotations

from engine.case import CaseFacts, PairKey
from engine.evidence import PairEvidence
from engine.limits import LimitState
from engine.planner import Decision
from schema import Comparison, EvidenceRef


def money(x: float | None) -> str:
    return "no cap" if x is None else f"${x:,.2f}".replace(".00", "")


def place(case: CaseFacts, scope_id: str) -> str:
    s = case.scope_by_id[scope_id]
    return s.region or s.country


def scope_refs(case: CaseFacts) -> list[EvidenceRef]:
    out = []
    for s in case.eligible_scopes:
        cap = "no scope cap recorded" if s.max_spend_usd is None else f"spend cap {money(s.max_spend_usd)}"
        out.append(EvidenceRef(source_id=s.scope_id, detail=f"Eligible placement in {s.region or s.country}; {cap}."))
    return out


def report_refs(case: CaseFacts, evidence: dict[PairKey, PairEvidence]) -> list[EvidenceRef]:
    out = []
    for p in case.pairs:
        ev, where = evidence[p.key], place(case, p.scope_id)
        out += [EvidenceRef(source_id=i, detail=f"{p.ad_id} in {where}: {case.req.success_event} {ev.outcome_status}"
                            + (f", {ev.outcomes} outcomes on ${ev.spend:g}" if ev.outcomes is not None else ""))
                for i in ev.outcome_ids]
        ratio = f", {ev.numerator}/{ev.denominator}" if ev.numerator is not None else ""
        out += [EvidenceRef(source_id=i, detail=f"{p.ad_id} in {where}: {case.req.secondary_metric} "
                            f"{ev.secondary_status}{ratio}") for i in ev.secondary_ids]
    return out


def delivery_refs(case: CaseFacts, decision: Decision) -> list[EvidenceRef]:
    out = []
    for f in decision.funded:
        pair = case.pair(f.key)
        if pair is None or not pair.deliveries:
            continue
        d = max(pair.deliveries, key=lambda d: (d.delivery_date, d.delivery_id))
        out.append(EvidenceRef(source_id=d.delivery_id, detail=f"{d.ad_id} ran in {place(case, d.scope_id)} on "
                               f"{d.delivery_date} and spent ${d.spend_usd:g}."))
    return out


def limit_refs(case: CaseFacts, limits: dict[PairKey, LimitState]) -> list[EvidenceRef]:
    """Every in-force ad limit on an eligible pair, plus that pair's latest delivery: a limit binds a placement, and
    its delivery shows what ran there (sample support: case_17 flips; precision 0.903 -> 0.901)."""
    out = []
    for p in case.pairs:
        lim = limits[p.key].in_force
        if lim is not None:
            amt = "no spend ceiling" if lim.max_spend_usd is None else f"{money(lim.max_spend_usd)} ad limit"
            out.append(EvidenceRef(source_id=lim.limit_id, detail=f"{p.ad_id} in {place(case, p.scope_id)}: {amt} "
                                   f"in force since {lim.effective_on}."))
            ran = [d for d in p.deliveries if d.delivery_date <= case.req.as_of]
            if ran:
                d = max(ran, key=lambda d: (d.delivery_date, d.delivery_id))
                out.append(EvidenceRef(source_id=d.delivery_id, detail=f"{d.ad_id} ran in {place(case, d.scope_id)} on "
                                       f"{d.delivery_date} and spent ${d.spend_usd:g} (placement under {lim.limit_id})."))
    return out


def build_refs(case: CaseFacts, evidence: dict[PairKey, PairEvidence], limits: dict[PairKey, LimitState],
               decision: Decision, comparisons: list[Comparison]) -> list[EvidenceRef]:
    req = case.req
    head = EvidenceRef(source_id=req.case_id, detail=f"Budget {money(req.budget_usd)}; objective {req.objective}; "
                       f"{req.secondary_metric} {req.secondary_operator} {req.secondary_limit_pct:g}%; "
                       f"evidence cutoff {req.as_of}.")
    tests = [EvidenceRef(source_id=c.comparison_id, detail=f"Completed test {c.comparison_id}: arms {', '.join(c.arms)}.")
             for c in comparisons if c.comparison_id]
    refs = [head] + scope_refs(case) + report_refs(case, evidence) + delivery_refs(case, decision) \
        + limit_refs(case, limits) + tests
    seen: set[str] = set()
    return [r for r in refs if not (r.source_id in seen or seen.add(r.source_id))]
