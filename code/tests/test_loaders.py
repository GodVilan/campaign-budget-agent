from __future__ import annotations

import sqlite3

import pytest

from loaders import DATASET_DIR, AdLimit, Dataset, OutcomeReport, load_table, visible

EXPECTED_ROWS = {
    "case_scopes": 1239, "ad_limits": 792, "ads": 221, "delivery_report": 2155,
    "outcome_reports": 4571, "secondary_reports": 2193, "ab_tests": 210, "video_segment_metrics": 594,
}


@pytest.mark.parametrize("table,n", sorted(EXPECTED_ROWS.items()))
def test_table_row_counts(ds: Dataset, table: str, n: int) -> None:
    assert len(ds.table(table)) == n


def test_requests_keep_file_order_and_types(ds: Dataset) -> None:
    assert len(ds.requests) == 500 and len(ds.sample_requests) == 37
    assert ds.requests[0].case_id == "case_36"  # first data row of marketing_requests.csv (S1)
    assert all(isinstance(r.budget_usd, float) for r in ds.requests)
    assert len({r.case_id for r in ds.requests}) == 500


def test_briefs_match_on_campaign_id_line(ds: Dataset) -> None:
    assert len(ds.briefs) == 30
    assert {r.campaign_id for r in ds.requests + ds.sample_requests} <= set(ds.briefs)
    assert ds.briefs["campaign_03"].path.endswith("starbucks.md")


def test_nullable_columns_load_as_none(ds: Dataset) -> None:
    assert any(s.max_spend_usd is None for s in ds.case_scopes)
    assert any(o.count is None and o.settles_on for o in ds.outcome_reports)


def test_visible_is_inclusive_of_as_of() -> None:
    rows = [OutcomeReport(f"r{i}", "d", "e", "outcome", 1, day, None, None)
            for i, day in enumerate(["2026-06-04", "2026-06-05", "2026-06-06"])]
    assert [r.report_id for r in visible(rows, "2026-06-05")] == ["r0", "r1"]


def test_visible_works_on_ad_limits(ds: Dataset) -> None:
    vis = visible(ds.ad_limits, "2026-01-01")
    assert all(isinstance(x, AdLimit) and x.reported_on <= "2026-01-01" for x in vis)


def test_sqlite_is_opened_read_only() -> None:
    con = sqlite3.connect(f"file:{DATASET_DIR / 'ads.sqlite'}?mode=ro", uri=True)
    with pytest.raises(sqlite3.OperationalError):
        con.execute("CREATE TABLE should_fail (x)")
    con.close()
    assert len(load_table("ads", Dataset().ads[0].__class__)) == 221
