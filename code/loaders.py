"""Typed, read-only loaders for the kickoff dataset. No decisions live here.

Every sqlite file is opened with mode=ro. Briefs are matched to campaigns on the
`Campaign ID` line inside each brief (SPEC_CARD 3.4), not on the file name.
"""
from __future__ import annotations

import csv
import re
import sqlite3
from dataclasses import dataclass, fields
from functools import cached_property
from pathlib import Path
from typing import Protocol, TypeVar

CODE_DIR = Path(__file__).resolve().parent
REPO_ROOT = CODE_DIR.parent
DATASET_DIR = REPO_ROOT / "dataset"


@dataclass(frozen=True)
class Request:
    case_id: str
    campaign_id: str
    question: str
    as_of: str
    decision_deadline: str
    budget_usd: float
    objective: str
    success_event: str
    outcome_value_usd: float | None
    incentive_cost_usd: float | None
    secondary_metric: str
    secondary_operator: str
    secondary_limit_pct: float


@dataclass(frozen=True)
class CaseScope:
    scope_id: str
    case_id: str | None
    country: str
    region: str | None
    audience: str
    platform: str
    channel: str
    device: str | None
    os: str | None
    language: str | None
    age_band: str | None
    eligible: int | None
    max_spend_usd: float | None


@dataclass(frozen=True)
class AdLimit:
    limit_id: str
    scope_id: str
    ad_id: str
    max_spend_usd: float | None
    remaining_capacity: int | None
    effective_on: str
    reported_on: str
    reason: str


@dataclass(frozen=True)
class Ad:
    ad_id: str
    campaign_id: str
    ad_copy: str | None
    cta: str | None
    media_path: str
    ad_source: str
    brand: str


@dataclass(frozen=True)
class Delivery:
    delivery_id: str
    scope_id: str
    delivery_date: str
    impressions: int
    clicks: int
    interactions: int | None
    video_starts: int | None
    spend_usd: float
    ad_id: str


@dataclass(frozen=True)
class OutcomeReport:
    report_id: str
    delivery_id: str
    event: str
    stage: str
    count: int | None
    reported_on: str
    settles_on: str | None
    measurement_definition: str | None


@dataclass(frozen=True)
class SecondaryReport:
    report_id: str
    delivery_id: str
    metric: str
    numerator: int | None
    denominator: int | None
    window_days: int
    reported_on: str
    settles_on: str | None


@dataclass(frozen=True)
class AbTestArm:
    comparison_id: str
    arm_id: str
    delivery_id: str
    assignment_method: str
    changed_element: str
    held_fixed: str
    reported_on: str


@dataclass(frozen=True)
class VideoSegment:
    segment_report_id: str
    delivery_id: str
    segment_start_ms: int
    segment_end_ms: int
    playbacks_at_start: int
    playbacks_at_end: int
    cta_clicks: int | None
    reported_on: str


@dataclass(frozen=True)
class Brief:
    campaign_id: str
    path: str
    title: str
    text: str


T = TypeVar("T")
TABLES: dict[str, type] = {
    "case_scopes": CaseScope, "ad_limits": AdLimit, "ads": Ad, "delivery_report": Delivery,
    "outcome_reports": OutcomeReport, "secondary_reports": SecondaryReport,
    "ab_tests": AbTestArm, "video_segment_metrics": VideoSegment,
}
_CAMPAIGN_LINE = re.compile(r"\*\*Campaign ID\*\*\s*`(campaign_\d+)`")


def load_table(table: str, cls: type[T], dataset_dir: Path = DATASET_DIR) -> list[T]:
    """Read one sqlite table read-only into frozen dataclasses (columns selected by field name)."""
    cols = [f.name for f in fields(cls)]  # type: ignore[arg-type]
    uri = f"file:{dataset_dir / (table + '.sqlite')}?mode=ro"
    con = sqlite3.connect(uri, uri=True)
    try:
        rows = con.execute(f"SELECT {', '.join(cols)} FROM {table}").fetchall()
    finally:
        con.close()
    return [cls(*r) for r in rows]


def _opt_float(value: str) -> float | None:
    return float(value) if value.strip() else None


def load_requests(path: Path) -> list[Request]:
    """Load a marketing-requests CSV in file order (S1)."""
    with open(path, encoding="utf-8", newline="") as f:
        raw = list(csv.DictReader(f))
    return [Request(
        case_id=r["case_id"], campaign_id=r["campaign_id"], question=r["question"], as_of=r["as_of"],
        decision_deadline=r["decision_deadline"], budget_usd=float(r["budget_usd"]),
        objective=r["objective"], success_event=r["success_event"],
        outcome_value_usd=_opt_float(r["outcome_value_usd"]),
        incentive_cost_usd=_opt_float(r["incentive_cost_usd"]),
        secondary_metric=r["secondary_metric"], secondary_operator=r["secondary_operator"],
        secondary_limit_pct=float(r["secondary_limit_pct"]),
    ) for r in raw]


def load_briefs(dataset_dir: Path = DATASET_DIR) -> dict[str, Brief]:
    """campaign_id -> Brief, matched on the brief's own `Campaign ID` line."""
    briefs: dict[str, Brief] = {}
    for p in sorted((dataset_dir / "campaign_briefs").glob("*.md")):
        text = p.read_text(encoding="utf-8")
        m = _CAMPAIGN_LINE.search(text)
        if not m:
            continue
        title = text.splitlines()[0].lstrip("# ").strip() if text else ""
        briefs[m.group(1)] = Brief(m.group(1), str(p.relative_to(dataset_dir)), title, text)
    return briefs


class Reported(Protocol):
    @property
    def reported_on(self) -> str: ...


R = TypeVar("R", bound=Reported)


def visible(rows: list[R], as_of: str) -> list[R]:
    """Rows reported on or before the cutoff (inclusive; SPEC_CARD 4.1). ISO dates compare as text."""
    return [r for r in rows if r.reported_on <= as_of]


class Dataset:
    """Lazy, read-only access to every kickoff table. Loading only; no joins that decide anything."""

    def __init__(self, dataset_dir: Path = DATASET_DIR) -> None:
        self.dir = dataset_dir
        self._tables: dict[str, list] = {}

    @cached_property
    def requests(self) -> list[Request]:
        return load_requests(self.dir / "marketing_requests.csv")

    @cached_property
    def sample_requests(self) -> list[Request]:
        return load_requests(self.dir / "sample_marketing_requests.csv")

    @cached_property
    def briefs(self) -> dict[str, Brief]:
        return load_briefs(self.dir)

    def table(self, name: str) -> list:
        if name not in self._tables:
            self._tables[name] = load_table(name, TABLES[name], self.dir)
        return self._tables[name]

    @property
    def case_scopes(self) -> list[CaseScope]:
        return self.table("case_scopes")

    @property
    def ad_limits(self) -> list[AdLimit]:
        return self.table("ad_limits")

    @property
    def ads(self) -> list[Ad]:
        return self.table("ads")

    @property
    def deliveries(self) -> list[Delivery]:
        return self.table("delivery_report")

    @property
    def outcome_reports(self) -> list[OutcomeReport]:
        return self.table("outcome_reports")

    @property
    def secondary_reports(self) -> list[SecondaryReport]:
        return self.table("secondary_reports")

    @property
    def ab_tests(self) -> list[AbTestArm]:
        return self.table("ab_tests")

    @property
    def video_segments(self) -> list[VideoSegment]:
        return self.table("video_segment_metrics")
