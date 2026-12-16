"""Validated agent reads that the engine applies (D3, agent-owned inputs; numbers stay engine-owned).

Each field is produced by the agent from free text (question, limit reason, measurement note, creative)
and reaches the engine only after the gate has found its quote verbatim in the cited source.
  creative_fit       S18  pair -> fit verified (True releases a fit_unverified pair; False withholds)
  outcome_values     S10  ad -> per-unit value quoted in the question (net_value)
  measurement_class  S8   report -> final | review_open | placeholder | incomplete | non_qualifying
  indivisible        S14  pair -> block USD (book the full block or nothing)
  max_blocks         S14  at most N funded allocations ("book at most one")
  conditions         S19  recorded conditions (kept in the trace; nothing enforces or reviews them yet)
  test_prices / test_timing  S16 test arithmetic inputs
"""
from __future__ import annotations

from dataclasses import dataclass, field

from engine.case import PairKey

MEASUREMENT_CLASSES = ("final", "review_open", "placeholder", "incomplete", "non_qualifying")
EXCLUDED_CLASSES = ("placeholder", "non_qualifying")   # snapshot is not admissible evidence
PENDING_CLASSES = ("review_open",)                      # snapshot exists but is still expected to change
PARTIAL_CLASSES = ("incomplete",)                       # snapshot covers part of the window


@dataclass(frozen=True)
class TestPrices:
    __test__ = False  # not a pytest class
    price_per_arm: float
    arms: int = 2
    one_time_fees: float = 0.0


@dataclass(frozen=True)
class TestTiming:
    __test__ = False  # not a pytest class
    start: str
    delivery_days: int
    review_days: int
    deadline: str


@dataclass
class Constraints:
    creative_fit: dict[PairKey, bool] = field(default_factory=dict)
    outcome_values: dict[str, float] = field(default_factory=dict)
    measurement_class: dict[str, str] = field(default_factory=dict)
    indivisible: dict[PairKey, float] = field(default_factory=dict)
    max_blocks: int | None = None
    conditions: list[str] = field(default_factory=list)
    test_prices: TestPrices | None = None
    test_timing: TestTiming | None = None
