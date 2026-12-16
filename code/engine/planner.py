"""Greedy allocation (S11) with scope caps (S12), ad limits (S13/S18) and budget (S17).

Candidates = eligible campaign pairs with a confirmed primary value, meets_limit true and a fundable
limit state (fail closed). Rank by objective per dollar: cost_per_outcome ascending; net_value/spend
and outcomes/spend descending. Ties -> more confirmed outcomes, then lower spend, then input order;
ties are logged. Amount = min(scope cap left, ad limit, budget left), floored to cents.
"""
from __future__ import annotations

import math
from collections import defaultdict
from dataclasses import dataclass, field

from engine.case import CaseFacts, PairKey
from engine.evidence import CONFIRMED, PairEvidence
from engine.limits import LimitState, floor_cents, scope_cap
from schema import DecisionMetric

USD_EPS = 0.005


@dataclass
class Funding:
    key: PairKey
    amount: float
    binding: str          # scope_cap | ad_limit | capacity | budget
    rank: float


@dataclass
class Decision:
    """The case's decision record: what was funded, what was rejected and why, what is left."""
    budget: float
    funded: list[Funding] = field(default_factory=list)
    rejected: list[tuple[PairKey, str]] = field(default_factory=list)
    ties: list[list[PairKey]] = field(default_factory=list)
    unallocated: float = 0.0
    unallocated_reason: str = ""


def rejection_reason(row: DecisionMetric, limit: LimitState) -> str | None:
    """Why a pair cannot be a candidate (fail closed), or None if it can."""
    if row.primary.status != CONFIRMED or row.primary.value is None:
        return f"primary {row.primary.status}"
    if row.secondary.status != CONFIRMED:
        return f"secondary {row.secondary.status}"
    if row.secondary.meets_limit is not True:
        return f"secondary {row.secondary.value}% fails {row.secondary.operator} {row.secondary.limit:g}"
    if not limit.fundable:
        return ", ".join(limit.flags) or "not fundable"
    return None


def rank_value(objective: str, row: DecisionMetric, ev: PairEvidence) -> float:
    """S11 objective per dollar, oriented so that smaller is better."""
    value = row.primary.value or 0.0
    if objective == "cost_per_outcome":
        return value
    per_dollar_base = value if objective == "net_value" else float(ev.outcomes or 0)
    return -(per_dollar_base / ev.spend) if ev.spend > 0 else -math.inf


def rank_candidates(case: CaseFacts, rows: dict[PairKey, DecisionMetric], evidence: dict[PairKey, PairEvidence],
                    limits: dict[PairKey, LimitState], decision: Decision) -> list[tuple[PairKey, float]]:
    """Filter to passing, fundable pairs and order them (S11 + tie-break); log ties."""
    cands = []
    for i, p in enumerate(case.pairs):
        reason = rejection_reason(rows[p.key], limits[p.key])
        if reason:
            decision.rejected.append((p.key, reason))
            continue
        ev = evidence[p.key]
        rank = round(rank_value(case.req.objective, rows[p.key], ev), 9)
        cands.append((rank, -(ev.outcomes or 0), ev.spend, i, p.key))
    cands.sort()
    by_rank: dict[float, list[PairKey]] = defaultdict(list)
    for c in cands:
        by_rank[c[0]].append(c[4])
    decision.ties = [keys for keys in by_rank.values() if len(keys) > 1]
    return [(c[4], c[0]) for c in cands]


def amount_for(key: PairKey, case: CaseFacts, limit: LimitState, used: dict[str, float],
               budget_left: float) -> tuple[float, str]:
    """Amount = min(scope cap left, ad limit, budget left) and the constraint that binds."""
    cap = scope_cap(case.scope_by_id[key[1]])
    options = [(budget_left, "budget")]
    if cap is not None:
        options.append((cap - used[key[1]], "scope_cap"))
    if limit.amount is not None:
        options.append((limit.amount, "capacity" if limit.capacity_binds else "ad_limit"))
    amount, binding = min(options, key=lambda o: o[0])
    return max(floor_cents(amount), 0.0), binding


def block_amount(key: PairKey, amount: float, binding: str, blocks: dict[PairKey, float]) -> tuple[float, str]:
    """S14: an indivisible block is booked in full or not at all."""
    if key not in blocks:
        return amount, binding
    block = blocks[key]
    return (block, "block") if amount + USD_EPS >= block else (0.0, f"block ${block:g} does not fit ({binding})")


def plan(case: CaseFacts, rows: dict[PairKey, DecisionMetric], evidence: dict[PairKey, PairEvidence],
         limits: dict[PairKey, LimitState], blocks: dict[PairKey, float] | None = None,
         max_blocks: int | None = None) -> Decision:
    """S11 greedy over ranked candidates; unallocated = budget - Σ allocations. S14 blocks/max_blocks."""
    decision = Decision(budget=case.req.budget_usd)
    used: dict[str, float] = defaultdict(float)
    left = case.req.budget_usd
    for key, rank in rank_candidates(case, rows, evidence, limits, decision):
        if max_blocks is not None and len(decision.funded) >= max_blocks:
            decision.rejected.append((key, f"at most {max_blocks} booking(s)"))
            continue
        amount, binding = amount_for(key, case, limits[key], used, left)
        amount, binding = block_amount(key, amount, binding, blocks or {})
        if amount < USD_EPS:
            decision.rejected.append((key, f"no room ({binding} exhausted)" if "block" not in binding else binding))
            continue
        decision.funded.append(Funding(key, amount, binding, rank))
        used[key[1]] += amount
        left = round(left - amount, 2)
    decision.unallocated = round(case.req.budget_usd - sum(f.amount for f in decision.funded), 2)
    decision.unallocated_reason = unallocated_reason(decision)
    return decision


def unallocated_reason(decision: Decision) -> str:
    if decision.unallocated < USD_EPS:
        return "budget fully allocated"
    if not decision.funded:
        return "no pair passed every gate"
    return "remaining passing pairs have no room under their caps or limits"
