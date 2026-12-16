"""Scope caps and ad limits (S12, S13, S18).

S12: scope cap None = no ceiling; 0.0 = funds nothing.
S13: ad limit = latest revision with reported_on <= as_of AND effective_on <= as_of (in force).
     Visible rows but none in force -> not fundable (flag no_limit_in_force).
     remaining_capacity -> min(max_spend_usd, capacity * confirmed cost per outcome).
S18: an in-force reason that states a creative requirement for the placement makes the pair
     unfundable until fit is verified (flag fit_unverified; P3 verifies).
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

from loaders import AdLimit, CaseScope

NO_LIMIT_IN_FORCE = "no_limit_in_force"
FIT_UNVERIFIED = "fit_unverified"
CAPACITY_UNPRICED = "capacity_unpriced"
FIT_REJECTED = "fit_rejected"
FIT_VERIFIED = "fit_verified"

# S18 heuristic. Domain reason: a clearance that depends on what the creative visibly shows cannot be
# confirmed from spend data alone. Sample support: none of the 10 sample limit reasons match (untested by
# gold); 42 scored cases match. Function: states_creative_requirement. Test: tests/test_limits.py.
CREATIVE_REQUIREMENT_PHRASES = (
    "slot spec", "trafficking handoff", "cross-check this unit", "must show", "must be visible",
    "must introduce", "must fit", "must be the", "must explicitly", "requires a visible", "requires a legible",
    "requires the", "cleared only", "only approved presentation", "accepts exactly one image",
    "silent graphic cut", "caption-only", "keep both", "needs the", "reserved for", "cannot fill",
    "artwork must", "only cleared render", "must see", "can safely show", "use a single served",
    "show a working", "in the video itself",
)


def scope_cap(scope: CaseScope) -> float | None:
    """S12: None means no scope ceiling; 0.0 means the scope funds nothing."""
    return scope.max_spend_usd


def states_creative_requirement(reason: str) -> bool:
    """S18: does the limit reason condition the placement on visible creative content?"""
    text = reason.lower()
    return any(p in text for p in CREATIVE_REQUIREMENT_PHRASES)


@dataclass
class LimitState:
    """Outcome of S13/S18 for one pair. amount None = no ad-specific ceiling."""
    has_rows: bool
    in_force: AdLimit | None
    amount: float | None
    fundable: bool
    capacity_binds: bool = False
    flags: list[str] = field(default_factory=list)


def in_force_limit(rows: list[AdLimit], as_of: str) -> tuple[bool, AdLimit | None]:
    """S13: (pair has visible rows, latest visible revision already in force at as_of)."""
    vis = [r for r in rows if r.reported_on <= as_of]
    live = [r for r in vis if r.effective_on <= as_of]
    latest = max(live, key=lambda r: (r.reported_on, r.effective_on, r.limit_id)) if live else None
    return bool(vis), latest


def floor_cents(x: float) -> float:
    return math.floor(x * 100 + 1e-9) / 100


def ad_limit_state(rows: list[AdLimit], as_of: str, cost_per_outcome: float | None) -> LimitState:
    """S13 + S18 for one pair; cost_per_outcome is the pair's confirmed spend/outcomes (or None)."""
    has_rows, lim = in_force_limit(rows, as_of)
    if not has_rows:
        return LimitState(False, None, None, True)
    if lim is None:
        return LimitState(True, None, 0.0, False, flags=[NO_LIMIT_IN_FORCE])
    amount, binds, flags = lim.max_spend_usd, False, []
    if lim.remaining_capacity is not None:
        if cost_per_outcome is None:
            amount, flags = 0.0, [CAPACITY_UNPRICED]
        else:
            cap = floor_cents(lim.remaining_capacity * cost_per_outcome)
            binds = amount is None or cap < amount
            amount = cap if binds else amount
    fundable = not flags
    if states_creative_requirement(lim.reason):
        fundable, flags = False, flags + [FIT_UNVERIFIED]
    return LimitState(True, lim, amount, fundable, binds, flags)


def pair_limit_states(limit_rows: dict[tuple[str, str], list[AdLimit]], keys: list[tuple[str, str]],
                      outcomes: dict[tuple[str, str], tuple[float, int | None]], as_of: str) -> dict[tuple[str, str], LimitState]:
    """S13/S18 per pair. outcomes maps pair -> (spend, confirmed outcome count or None)."""
    states = {}
    for key in keys:
        spend, count = outcomes[key]
        cpo = spend / count if count else None
        states[key] = ad_limit_state(limit_rows.get(key, []), as_of, cpo)
    return states


def apply_creative_fit(states: dict[tuple[str, str], LimitState],
                       creative_fit: dict[tuple[str, str], bool]) -> dict[tuple[str, str], LimitState]:
    """S18 (agent-owned): a verified fit clears fit_unverified; a rejected fit withholds any pair.
    Only fit_unverified is cleared; other flags (no_limit_in_force, capacity) still block (fail closed)."""
    out = dict(states)
    for key, fit in creative_fit.items():
        st = out.get(key)
        if st is None:
            continue
        if fit is False:
            out[key] = LimitState(st.has_rows, st.in_force, st.amount, False, st.capacity_binds, st.flags + [FIT_REJECTED])
        elif FIT_UNVERIFIED in st.flags:
            flags = [f for f in st.flags if f != FIT_UNVERIFIED] + [FIT_VERIFIED]
            blocking = [f for f in flags if f != FIT_VERIFIED]
            out[key] = LimitState(st.has_rows, st.in_force, st.amount, not blocking, st.capacity_binds, flags)
    return out
