"""Decision-metric rows (S3, S9, S10).

One row per delivered campaign pair in an eligible scope, passing or failing (S3). spend_usd and
qualifying_outcomes are always set (qualifying_outcomes is null unless confirmed). meets_limit is
null unless the secondary is confirmed (S5).
"""
from __future__ import annotations

from engine.case import CaseFacts, Pair, PairKey
from engine.evidence import CONFIRMED, COUNTED, UNAVAILABLE, PairEvidence, pool_pair
from loaders import Request
from schema import DecisionMetric, Primary, ScopeRef, Secondary

UNITS = {"cost_per_outcome": "USD", "net_value": "USD", "max_confirmed_outcomes": "count"}


def primary_value(req: Request, ev: PairEvidence, outcome_value: float | None) -> tuple[float | None, str]:
    """S9: cost_per_outcome = spend/outcomes; net_value = outcomes*(value - incentive) - spend;
    max_confirmed_outcomes = count. S10: no outcome value -> net_value unavailable.
    Zero confirmed outcomes makes cost_per_outcome undefined -> unavailable (OJ: denominator zero)."""
    status = ev.outcome_status
    if status not in COUNTED or ev.outcomes is None:
        return None, status
    if req.objective == "cost_per_outcome":
        return (round(ev.spend / ev.outcomes, 2), status) if ev.outcomes else (None, UNAVAILABLE)
    if req.objective == "net_value":
        if outcome_value is None:
            return None, UNAVAILABLE
        per_unit = outcome_value - (req.incentive_cost_usd or 0.0)
        return round(ev.outcomes * per_unit - ev.spend, 2), status
    return float(ev.outcomes), status


def meets(value: float, operator: str, limit: float) -> bool:
    return value <= limit if operator == "<=" else value >= limit


def secondary_block(req: Request, ev: PairEvidence) -> Secondary:
    """S9 rate = num/den*100 (2 dp); meets_limit only for a confirmed rate (S5)."""
    value = None
    if ev.secondary_status in COUNTED and ev.denominator:
        value = round((ev.numerator or 0) / ev.denominator * 100, 2)
    judged = value is not None and ev.secondary_status == CONFIRMED  # partial_window -> meets null (S5/S8)
    return Secondary(
        name=req.secondary_metric, value=value, unit="percent", status=ev.secondary_status,
        operator=req.secondary_operator, limit=req.secondary_limit_pct,
        meets_limit=meets(value, req.secondary_operator, req.secondary_limit_pct) if judged else None,
    )


def metric_row(req: Request, pair: Pair, ev: PairEvidence, outcome_value: float | None) -> DecisionMetric:
    value, status = primary_value(req, ev, outcome_value)
    return DecisionMetric(
        ad_variant_id=pair.ad_id, scope=ScopeRef(scope_id=pair.scope_id),
        primary=Primary(name=req.objective, value=value, unit=UNITS.get(req.objective, "USD"), status=status),
        secondary=secondary_block(req, ev), spend_usd=ev.spend, qualifying_outcomes=ev.outcomes,
    )


def evidence_by_pair(case: CaseFacts, report_class: dict[str, str] | None = None) -> dict[PairKey, PairEvidence]:
    return {p.key: pool_pair(p, case.outcomes, case.secondaries, case.req.as_of, report_class) for p in case.pairs}


def metric_rows(case: CaseFacts, evidence: dict[PairKey, PairEvidence],
                outcome_values: dict[str, float] | None = None) -> dict[PairKey, DecisionMetric]:
    """S3 rows for every eligible pair. S10: per-ad values (from P3) override the request column."""
    per_ad = outcome_values or {}
    return {p.key: metric_row(case.req, p, evidence[p.key], per_ad.get(p.ad_id, case.req.outcome_value_usd))
            for p in case.pairs}
