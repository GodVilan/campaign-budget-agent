"""Synthetic cases for engine tests, built through the real DataIndex (joins included)."""
from __future__ import annotations

from dataclasses import dataclass, field, replace

from engine.case import CaseFacts, DataIndex
from loaders import (AbTestArm, Ad, AdLimit, CaseScope, Delivery, OutcomeReport, Request, SecondaryReport,
                     VideoSegment)

AS_OF = "2026-06-10"


def req(**kw: object) -> Request:
    base = Request(case_id="case_t", campaign_id="campaign_t", question="(not read by v0)", as_of=AS_OF,
                   decision_deadline="2026-06-12", budget_usd=100.0, objective="cost_per_outcome",
                   success_event="order", outcome_value_usd=None, incentive_cost_usd=None,
                   secondary_metric="rate", secondary_operator="<=", secondary_limit_pct=10.0)
    return replace(base, **kw)  # type: ignore[arg-type]


def scope(sid: str, eligible: int = 1, cap: float | None = None, language: str | None = "en-US",
          case_id: str | None = "case_t") -> CaseScope:
    return CaseScope(sid, case_id, "US", sid, "aud", "Facebook", "facebook_feed", "mobile", "iOS", language,
                     "18+", eligible if case_id else None, cap if case_id else None)


def ad(aid: str, source: str = "campaign", copy: str = "Order now in the app.") -> Ad:
    return Ad(aid, "campaign_t", copy, "Order", "", source, "Brand")


def limit(lid: str, sid: str, aid: str, max_spend: float | None = 60.0, capacity: int | None = None,
          effective: str = "2026-06-05", reported: str = "2026-06-05", reason: str = "Approved ceiling.") -> AdLimit:
    return AdLimit(lid, sid, aid, max_spend, capacity, effective, reported, reason)


@dataclass
class FakeDataset:
    """Duck-types loaders.Dataset for DataIndex."""
    case_scopes: list[CaseScope] = field(default_factory=list)
    ads: list[Ad] = field(default_factory=list)
    deliveries: list[Delivery] = field(default_factory=list)
    outcome_reports: list[OutcomeReport] = field(default_factory=list)
    secondary_reports: list[SecondaryReport] = field(default_factory=list)
    ad_limits: list[AdLimit] = field(default_factory=list)
    ab_tests: list[AbTestArm] = field(default_factory=list)
    video_segments: list[VideoSegment] = field(default_factory=list)
    requests: list[Request] = field(default_factory=list)
    sample_requests: list[Request] = field(default_factory=list)
    briefs: dict = field(default_factory=dict)

    def pair(self, n: int, sid: str, aid: str, spend: float = 50.0, outcomes: int | None = 10,
             num: int | None = 1, den: int | None = 20, reported: str = "2026-06-05",
             settles: str | None = None, sec_settles: str | None = None, window: int = 3) -> str:
        """Add one delivery with an outcome and a secondary report; returns the delivery id."""
        did = f"delivery_{n}"
        self.deliveries.append(Delivery(did, sid, "2026-06-01", 1000, 50, None, None, spend, aid))
        self.outcome_reports.append(OutcomeReport(f"outcome-report_{n}", did, "order", "outcome", outcomes,
                                                  reported, settles, None))
        self.secondary_reports.append(SecondaryReport(f"secondary-report_{n}", did, "rate", num, den, window,
                                                      reported, sec_settles))
        return did

    def case(self, request: Request | None = None) -> CaseFacts:
        r = request or req()
        self.requests = [r]
        return DataIndex(self).case(r)  # type: ignore[arg-type]
