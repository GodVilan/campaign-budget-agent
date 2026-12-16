"""CSV writer for output.csv: compact JSON, S2 number rules, UTF-8, LF line endings.

S2: metric values are rounded to 2 dp and USD to cents; any number that is integral after
rounding is written as an int (55.0 -> 55). Booleans and None pass through unchanged.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any

from schema import COLUMNS, JSON_COLUMNS, OutputRow

DECIMALS = 2


def normalize_number(x: float | int) -> float | int:
    """Round to 2 dp; integral values become int. bool is left alone (it subclasses int)."""
    if isinstance(x, bool) or isinstance(x, int):
        return x
    r = round(float(x), DECIMALS)
    return int(r) if r.is_integer() else r


def normalize(obj: Any) -> Any:
    """Apply normalize_number recursively to every number inside lists and dicts."""
    if isinstance(obj, dict):
        return {k: normalize(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [normalize(v) for v in obj]
    if isinstance(obj, float | int) and not isinstance(obj, bool):
        return normalize_number(obj)
    return obj


def dump_json(value: list[dict[str, Any]]) -> str:
    """Compact single-line JSON with non-ASCII kept as UTF-8."""
    return json.dumps(normalize(value), separators=(",", ":"), ensure_ascii=False)


def row_cells(row: OutputRow) -> list[str]:
    """Serialize one row into the 8 CSV cells, in COLUMNS order.

    Optional fields left unset are omitted (exclude_unset), matching the gold style.
    The rationale's internal whitespace is collapsed so each record stays on one line.
    """
    data = row.model_dump(mode="json", exclude_unset=True)
    cells: list[str] = []
    for col in COLUMNS:
        value = data[col]
        if col in JSON_COLUMNS:
            cells.append(dump_json(value))
        elif col == "unallocated_budget_usd":
            cells.append(str(normalize_number(value)))
        elif col == "rationale":
            cells.append(" ".join(str(value).split()))
        else:
            cells.append(str(value))
    return cells


def write_output(rows: list[OutputRow], path: Path) -> None:
    """Write header plus one record per row: UTF-8, LF, minimal quoting."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(COLUMNS)
        for row in rows:
            w.writerow(row_cells(row))


def read_output(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    """Read an output-format CSV back as (header, records); no validation here."""
    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        header = next(reader, [])
        records = [dict(zip(header, r)) for r in reader]
    return header, records
