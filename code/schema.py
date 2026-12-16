"""Output contract for output.csv: one pydantic model per JSON column plus invariant checks.

Spec: problem_statement.md § Required Output, dataset/output_json.md, SPEC_CARD §2.
Invariants are plain functions returning a list of (error_type, message) pairs.
"""
from __future__ import annotations

from enum import StrEnum
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

USD_TOL = 0.01  # S2: numeric comparisons within ±0.01

COLUMNS: list[str] = [
    "case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json",
    "creative_recommendations_json", "comparisons_json", "evidence_refs_json", "rationale",
]
JSON_COLUMNS: list[str] = [c for c in COLUMNS if c.endswith("_json")]


class Status(StrEnum):
    confirmed = "confirmed"
    pending = "pending"
    unavailable = "unavailable"
    partial_window = "partial_window"
    projected = "projected"


class Operator(StrEnum):
    le = "<="
    ge = ">="


class _Strict(BaseModel):
    model_config = ConfigDict(extra="forbid")


class ScopeRef(_Strict):
    scope_id: str


class Allocation(_Strict):
    ad_variant_id: str
    scope: ScopeRef
    allocation_usd: float


class Primary(_Strict):
    name: str
    value: float | None
    unit: str
    status: Status


class Secondary(_Strict):
    name: str
    value: float | None
    unit: str
    status: Status
    operator: Operator
    limit: float
    meets_limit: bool | None
    numerator: int | None = None
    denominator: int | None = None


class DecisionMetric(_Strict):
    ad_variant_id: str
    scope: ScopeRef
    primary: Primary
    secondary: Secondary
    spend_usd: float | None = None  # gold omits these on 4/270 rows
    qualifying_outcomes: int | None = None


class CreativeRec(_Strict):
    ad_variant_id: str | None
    element: str
    proposed_change: str
    reference: str | None = None
    reason: str | None = None
    source_id: str | None = None


class Comparison(_Strict):
    status: Literal["analyzed", "proposed"]
    comparison_id: str | None
    arms: list[str]
    varied: list[str]
    held_fixed: list[str]
    finding: str | None = None
    decision_rule: str | None = None
    estimated_cost_usd: float | None = None
    available_for_test_usd: float | None = None
    fits_budget: bool | None = None
    fits_deadline: bool | None = None


class EvidenceRef(_Strict):
    source_id: str
    detail: str


class OutputRow(_Strict):
    """One output.csv record; field order equals COLUMNS."""
    case_id: str
    allocations_json: list[Allocation]
    unallocated_budget_usd: float
    decision_metrics_json: list[DecisionMetric]
    creative_recommendations_json: list[CreativeRec]
    comparisons_json: list[Comparison]
    evidence_refs_json: list[EvidenceRef]
    rationale: str = Field(min_length=1)


assert list(OutputRow.model_fields) == COLUMNS


Issue = tuple[str, str]


def check_unallocated(row: OutputRow, budget_usd: float) -> list[Issue]:
    """unallocated = budget - Σallocations (rollout only; PS: test costs never reduce it)."""
    total = sum(a.allocation_usd for a in row.allocations_json)
    if abs(budget_usd - total - row.unallocated_budget_usd) > USD_TOL:
        return [("unallocated_mismatch",
                 f"{row.case_id}: budget {budget_usd} - allocated {total} != {row.unallocated_budget_usd}")]
    return []


def check_allocations_positive(row: OutputRow) -> list[Issue]:
    return [("allocation_not_positive", f"{row.case_id}: {a.ad_variant_id}@{a.scope.scope_id}={a.allocation_usd}")
            for a in row.allocations_json if a.allocation_usd <= 0]


def check_metric_statuses(row: OutputRow) -> list[Issue]:
    """meets_limit null unless secondary confirmed; pending -> value null (S5)."""
    issues: list[Issue] = []
    for m in row.decision_metrics_json:
        key = f"{row.case_id}: {m.ad_variant_id}@{m.scope.scope_id}"
        sec, pri = m.secondary, m.primary
        if sec.meets_limit is not None and sec.status != Status.confirmed:
            issues.append(("meets_limit_without_confirmed", f"{key} secondary {sec.status}"))
        for part, metric in (("primary", pri), ("secondary", sec)):
            if metric.status == Status.pending and metric.value is not None:
                issues.append(("pending_with_value", f"{key} {part} value {metric.value}"))
    return issues


def check_comparisons(row: OutputRow) -> list[Issue]:
    issues: list[Issue] = []
    for c in row.comparisons_json:
        key = f"{row.case_id}: {c.status} {c.comparison_id}"
        if c.status == "analyzed" and (not c.comparison_id or not c.finding):
            issues.append(("analyzed_missing_id_or_finding", key))
        if c.status == "proposed" and (c.comparison_id is not None or not c.decision_rule):
            issues.append(("proposed_bad_id_or_rule", key))
        if None not in (c.fits_budget, c.estimated_cost_usd, c.available_for_test_usd):
            if c.fits_budget != (c.estimated_cost_usd <= c.available_for_test_usd + USD_TOL):
                issues.append(("fits_budget_inconsistent", key))
    return issues


def check_invariants(row: OutputRow, budget_usd: float) -> list[Issue]:
    return (check_unallocated(row, budget_usd) + check_allocations_positive(row)
            + check_metric_statuses(row) + check_comparisons(row))
