"""Visibility, latest snapshot, statuses and pooled pair values (S4, S5, S6, S7).

Status precedence when pooling deliveries: unavailable > pending > confirmed (a pair is only
confirmed when every delivery's report is confirmed). window_days never sets a status (S7).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import TypeVar

from engine.case import Pair
from engine.constraints import EXCLUDED_CLASSES, PARTIAL_CLASSES, PENDING_CLASSES
from loaders import OutcomeReport, SecondaryReport, visible

CONFIRMED, PENDING, UNAVAILABLE, PARTIAL = "confirmed", "pending", "unavailable", "partial_window"
_PRECEDENCE = (UNAVAILABLE, PENDING, PARTIAL, CONFIRMED)
COUNTED = (CONFIRMED, PARTIAL)

Snap = TypeVar("Snap", OutcomeReport, SecondaryReport)


def latest_snapshot(rows: list[Snap], as_of: str) -> Snap | None:
    """S4: the snapshot with the latest reported_on <= as_of (later snapshots supersede earlier)."""
    vis = visible(rows, as_of)
    return max(vis, key=lambda r: (r.reported_on, r.report_id)) if vis else None


def outcome_state(rep: OutcomeReport | None, as_of: str) -> tuple[str, int | None]:
    """S5/S6: no report -> unavailable; null count or settles_on > as_of -> pending."""
    if rep is None:
        return UNAVAILABLE, None
    if rep.count is None or (rep.settles_on is not None and rep.settles_on > as_of):
        return PENDING, None
    return CONFIRMED, rep.count


def secondary_state(rep: SecondaryReport | None, as_of: str) -> tuple[str, int | None, int | None]:
    """S5/S6: as outcome_state, plus denominator 0 -> unavailable. Returns (status, num, den)."""
    if rep is None:
        return UNAVAILABLE, None, None
    if rep.numerator is None or (rep.settles_on is not None and rep.settles_on > as_of):
        return PENDING, None, rep.denominator
    if not rep.denominator:
        return UNAVAILABLE, rep.numerator, rep.denominator
    return CONFIRMED, rep.numerator, rep.denominator


def worst(statuses: list[str]) -> str:
    """Pooling precedence: any unavailable -> unavailable, else any pending -> pending."""
    for s in _PRECEDENCE:
        if s in statuses:
            return s
    return UNAVAILABLE


@dataclass
class PairEvidence:
    """Pooled values for one (ad, scope) pair at the cutoff (S4)."""
    spend: float
    outcome_status: str
    outcomes: int | None
    secondary_status: str
    numerator: int | None
    denominator: int | None
    outcome_ids: list[str] = field(default_factory=list)
    secondary_ids: list[str] = field(default_factory=list)


def classed(rows: list[Snap], report_class: dict[str, str]) -> list[Snap]:
    """S8: drop snapshots the agent classified as inadmissible (placeholder, non_qualifying)."""
    return [r for r in rows if report_class.get(r.report_id) not in EXCLUDED_CLASSES]


def apply_class(status: str, rep_id: str | None, report_class: dict[str, str]) -> str:
    """S8: review_open -> pending; incomplete -> partial_window (only for an otherwise confirmed snapshot)."""
    cls = report_class.get(rep_id or "")
    if status == CONFIRMED and cls in PENDING_CLASSES:
        return PENDING
    if status == CONFIRMED and cls in PARTIAL_CLASSES:
        return PARTIAL
    return status


def pool_pair(pair: Pair, outcomes: dict[str, list[OutcomeReport]],
              secondaries: dict[str, list[SecondaryReport]], as_of: str,
              report_class: dict[str, str] | None = None) -> PairEvidence:
    """S4: Σspend/Σoutcomes and Σnum/Σden over the pair's deliveries, using each one's latest snapshot.
    S8: agent-classified measurement notes adjust admissibility and status (none in v0)."""
    rc = report_class or {}
    dels = [d for d in pair.deliveries if d.delivery_date <= as_of]
    o_stats, s_stats, o_ids, s_ids = [], [], [], []
    count = num = den = 0
    for d in dels:
        o_rep = latest_snapshot(classed(outcomes.get(d.delivery_id, []), rc), as_of)
        s_rep = latest_snapshot(classed(secondaries.get(d.delivery_id, []), rc), as_of)
        o_st, c = outcome_state(o_rep, as_of)
        s_st, n, dn = secondary_state(s_rep, as_of)
        o_st = apply_class(o_st, o_rep.report_id if o_rep else None, rc)
        s_st = apply_class(s_st, s_rep.report_id if s_rep else None, rc)
        c = c if o_st in COUNTED else None
        n = n if s_st in COUNTED else None
        o_stats.append(o_st)
        s_stats.append(s_st)
        count, num, den = count + (c or 0), num + (n or 0), den + (dn or 0)
        o_ids += [o_rep.report_id] if o_rep else []
        s_ids += [s_rep.report_id] if s_rep else []
    o_status, s_status = worst(o_stats), worst(s_stats)
    return PairEvidence(
        spend=round(sum(d.spend_usd for d in dels), 2), outcome_status=o_status,
        outcomes=count if o_status in COUNTED else None, secondary_status=s_status,
        numerator=num if s_status in COUNTED else None,
        denominator=den if s_status in (CONFIRMED, PARTIAL, PENDING) and den else None,
        outcome_ids=o_ids, secondary_ids=s_ids,
    )
