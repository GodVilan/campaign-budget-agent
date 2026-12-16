from __future__ import annotations

import csv
import json
from pathlib import Path

import pytest

import validator
from conftest import empty_row
from loaders import DATASET_DIR, Dataset
from writer import write_output

REQUESTS = DATASET_DIR / "marketing_requests.csv"
BAD_DM = [{"ad_variant_id": "ad_1", "scope": {"scope_id": "scope_1"},
           "primary": {"name": "cost_per_outcome", "value": 5, "unit": "USD", "status": "done"},
           "secondary": {"name": "r", "value": 1, "unit": "percent", "status": "confirmed",
                         "operator": "<=", "limit": 10, "meets_limit": True}}]


@pytest.fixture()
def baseline_csv(ds: Dataset, tmp_path: Path) -> Path:
    path = tmp_path / "baseline.csv"
    write_output([empty_row(r) for r in ds.requests], path)
    return path


def rewrite(src: Path, dst: Path, header: list[str] | None = None, drop_last: bool = False,
            first_row: dict[str, str] | None = None) -> Path:
    with open(src, encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    if header is not None:
        rows[0] = header
    if drop_last:
        rows = rows[:-1]
    if first_row:
        rows[1] = [first_row.get(col, cell) for col, cell in zip(rows[0], rows[1])]
    with open(dst, "w", encoding="utf-8", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows(rows)
    return dst


def kinds(path: Path, requests: Path = REQUESTS) -> set[str]:
    return {k for k, _ in validator.validate(path, requests)}


def test_baseline_passes(baseline_csv: Path) -> None:
    assert validator.validate(baseline_csv, REQUESTS) == []
    assert validator.main([str(baseline_csv)]) == 0


def test_gold_samples_pass() -> None:
    gold = DATASET_DIR / "sample_output.csv"
    assert validator.validate(gold, DATASET_DIR / "sample_marketing_requests.csv") == []


@pytest.mark.parametrize("name,kwargs,expected", [
    ("header", {"header": ["case_id", "allocations"]}, "header"),
    ("rows499", {"drop_last": True}, "row_count"),
    ("bad_enum", {"first_row": {"decision_metrics_json": json.dumps(BAD_DM)}}, "schema.enum"),
    ("unallocated", {"first_row": {"unallocated_budget_usd": "1"}}, "unallocated_mismatch"),
    ("non_array", {"first_row": {"allocations_json": "{}"}}, "json_not_array"),
])
def test_bad_files_fail(baseline_csv: Path, tmp_path: Path, name: str, kwargs: dict, expected: str) -> None:
    bad = rewrite(baseline_csv, tmp_path / f"{name}.csv", **kwargs)
    assert expected in kinds(bad)
    assert validator.main([str(bad)]) == 1


def test_crlf_rejected(baseline_csv: Path, tmp_path: Path) -> None:
    bad = tmp_path / "crlf.csv"
    bad.write_bytes(baseline_csv.read_bytes().replace(b"\n", b"\r\n"))
    assert "line_endings" in kinds(bad)
