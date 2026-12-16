"""Per-case evidence index (joins only, no decisions).

Joins follow SPEC_CARD §3: case_id -> case_scopes -> delivery_report (by scope_id) -> reports
(by delivery_id); ad_id -> ads; (scope_id, ad_id) -> ad_limits; comparison arms by delivery_id.
Peer scopes have no case_id, so peer deliveries never enter a case's pairs (S15).
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field

from loaders import (AbTestArm, Ad, AdLimit, CaseScope, Dataset, Delivery, OutcomeReport, Request,
                     SecondaryReport, VideoSegment)

PairKey = tuple[str, str]  # (ad_id, scope_id)


@dataclass(frozen=True)
class Pair:
    """A delivered (ad, scope) pair of one case with its deliveries (S3, S4)."""
    ad_id: str
    scope_id: str
    deliveries: tuple[Delivery, ...]

    @property
    def key(self) -> PairKey:
        return (self.ad_id, self.scope_id)


@dataclass
class CaseFacts:
    """Everything the engine may read for one request; built once per case."""
    req: Request
    scopes: list[CaseScope]
    pairs: list[Pair]                       # campaign pairs in eligible scopes (S3)
    ineligible_pairs: list[Pair]            # campaign pairs in ineligible scopes (never rows, never funded)
    outcomes: dict[str, list[OutcomeReport]]        # delivery_id -> reports for req.success_event
    secondaries: dict[str, list[SecondaryReport]]   # delivery_id -> reports for req.secondary_metric
    limits: dict[PairKey, list[AdLimit]]            # (ad, scope) -> all limit rows
    tests: dict[str, list[AbTestArm]]               # comparison_id -> arm rows touching this case
    segments: dict[str, list[VideoSegment]]         # delivery_id -> segments
    ads: dict[str, Ad]
    deliveries: dict[str, Delivery]
    id_dates: dict[str, str | None] = field(repr=False, default_factory=dict)

    @property
    def scope_by_id(self) -> dict[str, CaseScope]:
        return {s.scope_id: s for s in self.scopes}

    @property
    def eligible_scopes(self) -> list[CaseScope]:
        return [s for s in self.scopes if s.eligible == 1]

    def pair(self, key: PairKey) -> Pair | None:
        return next((p for p in self.pairs if p.key == key), None)


class DataIndex:
    """Groups every table once so building a CaseFacts is a set of dictionary lookups."""

    def __init__(self, ds: Dataset) -> None:
        self.ds = ds
        self.ads = {a.ad_id: a for a in ds.ads}
        self.deliveries = {d.delivery_id: d for d in ds.deliveries}
        self.scopes_by_case: dict[str, list[CaseScope]] = defaultdict(list)
        for s in ds.case_scopes:
            if s.case_id:
                self.scopes_by_case[s.case_id].append(s)
        self.deliv_by_scope: dict[str, list[Delivery]] = defaultdict(list)
        self.deliv_by_ad: dict[str, list[Delivery]] = defaultdict(list)
        for d in ds.deliveries:
            self.deliv_by_scope[d.scope_id].append(d)
            self.deliv_by_ad[d.ad_id].append(d)
        self.scope_by_id = {s.scope_id: s for s in ds.case_scopes}
        self._group_reports(ds)
        self.id_dates = build_id_dates(ds)

    def _group_reports(self, ds: Dataset) -> None:
        self.outcomes: dict[tuple[str, str], list[OutcomeReport]] = defaultdict(list)
        self.outcomes_by_delivery: dict[str, list[OutcomeReport]] = defaultdict(list)
        for r in ds.outcome_reports:
            self.outcomes[(r.delivery_id, r.event)].append(r)
            self.outcomes_by_delivery[r.delivery_id].append(r)
        self.secondaries: dict[tuple[str, str], list[SecondaryReport]] = defaultdict(list)
        self.secondaries_by_delivery: dict[str, list[SecondaryReport]] = defaultdict(list)
        for r in ds.secondary_reports:
            self.secondaries[(r.delivery_id, r.metric)].append(r)
            self.secondaries_by_delivery[r.delivery_id].append(r)
        self.limits: dict[tuple[str, str], list[AdLimit]] = defaultdict(list)
        for lim in ds.ad_limits:
            self.limits[(lim.ad_id, lim.scope_id)].append(lim)
        self.arms_by_delivery: dict[str, list[AbTestArm]] = defaultdict(list)
        self.arms_by_test: dict[str, list[AbTestArm]] = defaultdict(list)
        for a in ds.ab_tests:
            self.arms_by_delivery[a.delivery_id].append(a)
            self.arms_by_test[a.comparison_id].append(a)
        self.segments: dict[str, list[VideoSegment]] = defaultdict(list)
        for v in ds.video_segments:
            self.segments[v.delivery_id].append(v)

    def pairs_for(self, scopes: list[CaseScope]) -> tuple[list[Pair], list[Pair]]:
        """Campaign-ad pairs in the case's scopes, split by eligibility; deterministic order."""
        eligible, ineligible = [], []
        for s in scopes:
            grouped: dict[str, list[Delivery]] = defaultdict(list)
            for d in sorted(self.deliv_by_scope[s.scope_id], key=lambda d: (d.delivery_date, d.delivery_id)):
                if self.ads[d.ad_id].ad_source == "campaign":
                    grouped[d.ad_id].append(d)
            for ad_id, dels in grouped.items():
                (eligible if s.eligible == 1 else ineligible).append(Pair(ad_id, s.scope_id, tuple(dels)))
        return eligible, ineligible

    def case(self, req: Request) -> CaseFacts:
        scopes = self.scopes_by_case.get(req.case_id, [])
        pairs, inel = self.pairs_for(scopes)
        all_dels = [d for p in pairs + inel for d in p.deliveries]
        tests: dict[str, list[AbTestArm]] = {}
        for d in all_dels:
            for arm in self.arms_by_delivery.get(d.delivery_id, []):
                tests[arm.comparison_id] = self.arms_by_test[arm.comparison_id]
        return CaseFacts(
            req=req, scopes=scopes, pairs=pairs, ineligible_pairs=inel,
            outcomes={d.delivery_id: self.outcomes.get((d.delivery_id, req.success_event), []) for d in all_dels},
            secondaries={d.delivery_id: self.secondaries.get((d.delivery_id, req.secondary_metric), []) for d in all_dels},
            limits={p.key: self.limits.get(p.key, []) for p in pairs + inel},
            tests=tests, segments={d.delivery_id: self.segments.get(d.delivery_id, []) for d in all_dels},
            ads=self.ads, deliveries=self.deliveries, id_dates=self.id_dates,
        )


def build_id_dates(ds: Dataset) -> dict[str, str | None]:
    """Every citable id -> the date it became visible (None = undated catalog row)."""
    dates: dict[str, str | None] = {r.case_id: None for r in ds.requests + ds.sample_requests}
    dates.update({c: None for c in ds.briefs})
    dates.update({s.scope_id: None for s in ds.case_scopes})
    dates.update({a.ad_id: None for a in ds.ads})
    dates.update({d.delivery_id: d.delivery_date for d in ds.deliveries})
    dates.update({r.report_id: r.reported_on for r in ds.outcome_reports})
    dates.update({r.report_id: r.reported_on for r in ds.secondary_reports})
    dates.update({lim.limit_id: lim.reported_on for lim in ds.ad_limits})
    dates.update({v.segment_report_id: v.reported_on for v in ds.video_segments})
    for arm in ds.ab_tests:
        dates[arm.comparison_id] = max(dates.get(arm.comparison_id) or "", arm.reported_on)
    return dates
