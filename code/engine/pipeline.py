"""One deterministic pass: evidence -> metric rows -> limits -> plan, under optional agent constraints (D3)."""
from __future__ import annotations

from dataclasses import dataclass

from engine.case import CaseFacts, PairKey
from engine.constraints import Constraints
from engine.evidence import PairEvidence
from engine.limits import LimitState, apply_creative_fit, pair_limit_states
from engine.metrics import evidence_by_pair, metric_rows
from engine.planner import Decision, plan
from schema import DecisionMetric


@dataclass
class EnginePlan:
    evidence: dict[PairKey, PairEvidence]
    rows: dict[PairKey, DecisionMetric]
    limits: dict[PairKey, LimitState]
    decision: Decision


def compute(case: CaseFacts, constraints: Constraints | None = None) -> EnginePlan:
    c = constraints or Constraints()
    evidence = evidence_by_pair(case, c.measurement_class)
    rows = metric_rows(case, evidence, c.outcome_values)
    states = pair_limit_states(case.limits, [p.key for p in case.pairs],
                               {k: (e.spend, e.outcomes) for k, e in evidence.items()}, case.req.as_of)
    limits = apply_creative_fit(states, c.creative_fit)
    decision = plan(case, rows, evidence, limits, c.indivisible, c.max_blocks)
    return EnginePlan(evidence, rows, limits, decision)
