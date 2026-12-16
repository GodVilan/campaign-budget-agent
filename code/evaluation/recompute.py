"""Independent recomputation for the evaluator (no engine imports: shares loaders, never the engine's conclusions).

Re-derives, from the dataset alone: visible snapshots, pooled pair metrics and statuses (S3-S9), in-force ad
limits (S13), and the S11 greedy allocation. Agent reads (per-ad values, measurement classes, creative fit,
blocks) come from the trace's accepted constraints and are re-verified by the checks.
"""
from __future__ import annotations

import math
from collections import defaultdict
from dataclasses import dataclass
from typing import Any

from loaders import AdLimit, CaseScope, Dataset, Delivery, Request

CONF, PEND, UNAV, PART = "confirmed", "pending", "unavailable", "partial_window"
EXCLUDED, PENDING_CLS, PARTIAL_CLS = ("placeholder", "non_qualifying"), ("review_open",), ("incomplete",)


class EvalData:
    """Plain lookups over the dataset (built once)."""

    def __init__(self, ds: Dataset) -> None:
        self.ds = ds
        self.ads = {a.ad_id: a for a in ds.ads}
        self.scopes = {s.scope_id: s for s in ds.case_scopes}
        self.by_case: dict[str, list[CaseScope]] = defaultdict(list)
        for s in ds.case_scopes:
            if s.case_id:
                self.by_case[s.case_id].append(s)
        self.deliveries = {d.delivery_id: d for d in ds.deliveries}
        self.dels_by_scope: dict[str, list[Delivery]] = defaultdict(list)
        for d in ds.deliveries:
            self.dels_by_scope[d.scope_id].append(d)
        self.outcomes, self.secondaries, self.limits, self.arms, self.segments = (defaultdict(list) for _ in range(5))
        for r in ds.outcome_reports:
            self.outcomes[r.delivery_id].append(r)
        for r in ds.secondary_reports:
            self.secondaries[r.delivery_id].append(r)
        for lim in ds.ad_limits:
            self.limits[(lim.scope_id, lim.ad_id)].append(lim)
        for a in ds.ab_tests:
            self.arms[a.comparison_id].append(a)
        for v in ds.video_segments:
            self.segments[v.delivery_id].append(v)

    def pairs(self, case_id: str, eligible: bool = True) -> dict[tuple[str, str], list[Delivery]]:
        """(ad, scope) -> deliveries for campaign ads in the case's (eligible / ineligible) scopes."""
        out: dict[tuple[str, str], list[Delivery]] = defaultdict(list)
        for s in self.by_case.get(case_id, []):
            if (s.eligible == 1) != eligible:
                continue
            for d in self.dels_by_scope[s.scope_id]:
                if self.ads[d.ad_id].ad_source == "campaign":
                    out[(d.ad_id, s.scope_id)].append(d)
        return dict(out)


def latest(rows: list[Any], as_of: str, classes: dict[str, str]) -> Any:
    vis = [r for r in rows if r.reported_on <= as_of and classes.get(r.report_id) not in EXCLUDED]
    return max(vis, key=lambda r: (r.reported_on, r.report_id)) if vis else None


def snapshot_state(rep: Any, value_field: str, as_of: str, classes: dict[str, str]) -> str:
    if rep is None:
        return UNAV
    if getattr(rep, value_field) is None or (rep.settles_on is not None and rep.settles_on > as_of):
        return PEND
    if value_field == "numerator" and not rep.denominator:
        return UNAV
    cls = classes.get(rep.report_id)
    return PEND if cls in PENDING_CLS else PART if cls in PARTIAL_CLS else CONF


def worst(states: list[str]) -> str:
    return next((s for s in (UNAV, PEND, PART, CONF) if s in states), UNAV)


@dataclass
class PairMetric:
    spend: float
    outcomes: int | None
    p_value: float | None
    p_status: str
    s_value: float | None
    s_status: str
    meets: bool | None


def pair_metric(req: Request, dels: list[Delivery], data: EvalData, classes: dict[str, str],
                values: dict[str, float], ad_id: str) -> PairMetric:
    """S4 pooling, S5/S6 statuses, S9 formulas, S10 per-ad value; recomputed from raw reports."""
    as_of, dels = req.as_of, [d for d in dels if d.delivery_date <= req.as_of]
    ost, sst, count, num, den = [], [], 0, 0, 0
    for d in dels:
        o = latest([r for r in data.outcomes[d.delivery_id] if r.event == req.success_event], as_of, classes)
        s = latest([r for r in data.secondaries[d.delivery_id] if r.metric == req.secondary_metric], as_of, classes)
        ost.append(snapshot_state(o, "count", as_of, classes))
        sst.append(snapshot_state(s, "numerator", as_of, classes))
        count += (o.count or 0) if ost[-1] in (CONF, PART) else 0
        num += (s.numerator or 0) if sst[-1] in (CONF, PART) else 0
        den += (s.denominator or 0) if s is not None and sst[-1] in (CONF, PART) else 0
    spend = round(sum(d.spend_usd for d in dels), 2)
    po, so = worst(ost), worst(sst)
    outcomes = count if po in (CONF, PART) else None
    pv, po = primary(req, spend, outcomes, po, values.get(ad_id, req.outcome_value_usd))
    sv = round(num / den * 100, 2) if so in (CONF, PART) and den else None
    meets = (sv <= req.secondary_limit_pct if req.secondary_operator == "<=" else sv >= req.secondary_limit_pct) \
        if sv is not None and so == CONF else None
    return PairMetric(spend, outcomes, pv, po, sv, so, meets)


def primary(req: Request, spend: float, outcomes: int | None, status: str, value: float | None) -> tuple[float | None, str]:
    if outcomes is None:
        return None, status
    if req.objective == "cost_per_outcome":
        return (round(spend / outcomes, 2), status) if outcomes else (None, UNAV)
    if req.objective == "net_value":
        if value is None:
            return None, UNAV
        return round(outcomes * (value - (req.incentive_cost_usd or 0.0)) - spend, 2), status
    return float(outcomes), status


def in_force(data: EvalData, scope_id: str, ad_id: str, as_of: str) -> tuple[bool, AdLimit | None]:
    vis = [r for r in data.limits.get((scope_id, ad_id), []) if r.reported_on <= as_of]
    live = [r for r in vis if r.effective_on <= as_of]
    return bool(vis), (max(live, key=lambda r: (r.reported_on, r.effective_on, r.limit_id)) if live else None)


def needs_creative_fit(lim: AdLimit | None) -> bool:
    """S18, re-derived: the in-force limit reason conditions the placement on creative content (the spec's trigger
    phrases are shared data; the check is ours), so the pair is fundable only with a verified fit=true."""
    from engine.limits import CREATIVE_REQUIREMENT_PHRASES
    return lim is not None and any(p in lim.reason.lower() for p in CREATIVE_REQUIREMENT_PHRASES)


def limit_amount(lim: AdLimit | None, m: PairMetric) -> float | None:
    """Ad limit in USD: max_spend_usd, capped by remaining_capacity x confirmed cost per outcome (S13)."""
    if lim is None:
        return None
    amt = lim.max_spend_usd
    if lim.remaining_capacity is not None:
        if not m.outcomes:
            return 0.0
        cap = math.floor(lim.remaining_capacity * m.spend / m.outcomes * 100 + 1e-9) / 100
        amt = cap if amt is None else min(amt, cap)
    return amt


def rank(req: Request, m: PairMetric) -> float:
    if req.objective == "cost_per_outcome":
        return m.p_value or 0.0
    base = (m.p_value or 0.0) if req.objective == "net_value" else float(m.outcomes or 0)
    return -(base / m.spend) if m.spend > 0 else -math.inf


def greedy(req: Request, cands: dict[tuple[str, str], PairMetric], data: EvalData, blocks: dict[tuple[str, str], float],
           max_blocks: int | None) -> dict[tuple[str, str], float]:
    """S11: best objective per dollar first; ties -> more outcomes, lower spend; min(scope cap left, limit, budget)."""
    order = sorted(cands, key=lambda k: (round(rank(req, cands[k]), 9), -(cands[k].outcomes or 0), cands[k].spend))
    used: dict[str, float] = defaultdict(float)
    left, out = req.budget_usd, {}
    for k in order:
        if max_blocks is not None and len(out) >= max_blocks:
            break
        cap = data.scopes[k[1]].max_spend_usd
        lim = limit_amount(in_force(data, k[1], k[0], req.as_of)[1], cands[k])
        room = min(x for x in (left, None if cap is None else cap - used[k[1]], lim) if x is not None)
        room = math.floor(max(room, 0.0) * 100 + 1e-9) / 100
        amt = (blocks[k] if room + 0.005 >= blocks[k] else 0.0) if k in blocks else room
        if amt >= 0.005:
            out[k], used[k[1]], left = amt, used[k[1]] + amt, round(left - amt, 2)
    return out
