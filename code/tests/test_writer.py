from __future__ import annotations

import json
from pathlib import Path

from schema import COLUMNS, JSON_COLUMNS, OutputRow
from writer import dump_json, normalize, normalize_number, read_output, write_output


def sample_row() -> OutputRow:
    return OutputRow.model_validate({
        "case_id": "case_x",
        "allocations_json": [{"ad_variant_id": "ad_1", "scope": {"scope_id": "scope_1"}, "allocation_usd": 55.0}],
        "unallocated_budget_usd": 125.004,
        "decision_metrics_json": [{
            "ad_variant_id": "ad_1", "scope": {"scope_id": "scope_1"},
            "primary": {"name": "cost_per_outcome", "value": 3.3333, "unit": "USD", "status": "confirmed"},
            "secondary": {"name": "r", "value": None, "unit": "percent", "status": "pending",
                          "operator": "<=", "limit": 10.0, "meets_limit": None},
            "spend_usd": 72.0, "qualifying_outcomes": 0}],
        "creative_recommendations_json": [{"ad_variant_id": None, "element": "video opening",
                                           "proposed_change": "Open with “Order ahead”, then cut.",
                                           "reference": "00:03–00:04"}],
        "comparisons_json": [], "evidence_refs_json": [{"source_id": "case_x", "detail": "café, “quoted”, a,b"}],
        "rationale": "Line one.\nLine two,  with a comma.",
    })


def test_number_rules() -> None:
    assert normalize_number(55.0) == 55 and isinstance(normalize_number(55.0), int)
    assert normalize_number(3.3333) == 3.33
    assert normalize_number(12.004) == 12 and normalize_number(0) == 0
    assert normalize({"a": True, "b": [1.999, None, "x"]}) == {"a": True, "b": [2, None, "x"]}


def test_dump_is_compact_utf8() -> None:
    text = dump_json([{"k": "café", "v": 1.0}])
    assert text == '[{"k":"café","v":1}]'


def test_round_trip(tmp_path: Path) -> None:
    path = tmp_path / "out.csv"
    row = sample_row()
    write_output([row], path)
    raw = path.read_bytes()
    assert b"\r" not in raw and raw.count(b"\n") == 2  # header + one record, LF only
    raw.decode("utf-8")
    header, records = read_output(path)
    assert header == COLUMNS and len(records) == 1
    expected = normalize(row.model_dump(mode="json", exclude_unset=True))
    for col in JSON_COLUMNS:
        assert json.loads(records[0][col]) == expected[col]
    assert records[0]["unallocated_budget_usd"] == "125"
    assert records[0]["rationale"] == "Line one. Line two, with a comma."
    dm = json.loads(records[0]["decision_metrics_json"])[0]
    assert dm["secondary"]["value"] is None and dm["qualifying_outcomes"] == 0  # null pending, 0 measured
    assert "numerator" not in dm["secondary"]  # unset optional fields are omitted
    assert OutputRow.model_validate({**records[0], **{c: json.loads(records[0][c]) for c in JSON_COLUMNS}})
