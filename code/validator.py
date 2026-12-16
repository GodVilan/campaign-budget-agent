"""Validate an output.csv against the published contract, the schema and the invariants.

Usage: python code/validator.py OUTPUT_CSV [--requests dataset/marketing_requests.csv]
Exit status 0 when clean, 1 on any error. Prints error counts by type plus a few examples.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from pydantic import ValidationError

from loaders import DATASET_DIR, Request, load_requests
from schema import COLUMNS, JSON_COLUMNS, Issue, OutputRow, check_invariants

EXAMPLES_PER_TYPE = 3


def read_text(path: Path) -> tuple[str | None, list[Issue]]:
    """UTF-8 and LF checks on the raw bytes."""
    raw = path.read_bytes()
    issues: list[Issue] = []
    if b"\r" in raw:
        issues.append(("line_endings", "file contains CR characters; LF only"))
    try:
        return raw.decode("utf-8"), issues
    except UnicodeDecodeError as e:
        return None, issues + [("encoding", f"not UTF-8: {e}")]


def parse_json_cells(case_id: str, record: dict[str, str]) -> tuple[dict[str, Any], list[Issue]]:
    """Each _json cell must be a single-line JSON array of objects."""
    parsed: dict[str, Any] = {}
    issues: list[Issue] = []
    for col in JSON_COLUMNS:
        cell = record[col]
        if "\n" in cell:
            issues.append(("json_not_single_line", f"{case_id}.{col}"))
        try:
            value = json.loads(cell)
        except json.JSONDecodeError:
            issues.append(("json_parse", f"{case_id}.{col}: {cell[:60]!r}"))
            continue
        if not isinstance(value, list):
            issues.append(("json_not_array", f"{case_id}.{col}: {type(value).__name__}"))
            continue
        if any(not isinstance(v, dict) for v in value):
            issues.append(("json_not_object", f"{case_id}.{col}: array holds a non-object"))
            continue
        parsed[col] = value
    return parsed, issues


def validate_record(record: dict[str, str], budgets: dict[str, float]) -> list[Issue]:
    case_id = record["case_id"]
    parsed, issues = parse_json_cells(case_id, record)
    if issues:
        return issues
    try:
        row = OutputRow.model_validate({**record, **parsed})
    except ValidationError as e:
        return [(f"schema.{err['type']}", f"{case_id}: {'.'.join(map(str, err['loc']))}: {err['msg']}")
                for err in e.errors()]
    if case_id not in budgets:
        return []  # reported once as unknown_case_id
    return check_invariants(row, budgets[case_id])


def check_coverage(case_ids: list[str], expected: list[str]) -> list[Issue]:
    issues: list[Issue] = []
    if len(case_ids) != len(expected):
        issues.append(("row_count", f"{len(case_ids)} data rows, expected {len(expected)}"))
    counts = Counter(case_ids)
    issues += [("duplicate_case_id", f"{c} x{n}") for c, n in counts.items() if n > 1]
    known = set(expected)
    issues += [("unknown_case_id", c) for c in counts if c not in known]
    issues += [("missing_case_id", c) for c in expected if c not in counts]
    return issues


def validate(path: Path, requests_path: Path) -> list[Issue]:
    return validate_against(path, load_requests(requests_path))


def validate_against(path: Path, requests: list[Request]) -> list[Issue]:
    """Validate an output file against an explicit request list (used by main.py --limit runs)."""
    text, issues = read_text(path)
    if text is None:
        return issues
    reader = csv.reader(io.StringIO(text, newline=""))
    header = next(reader, [])
    if header != COLUMNS:
        return issues + [("header", f"got {header}")]
    budgets = {r.case_id: r.budget_usd for r in requests}
    case_ids: list[str] = []
    for n, cells in enumerate(reader, start=2):
        if len(cells) != len(COLUMNS):
            issues.append(("field_count", f"record {n}: {len(cells)} fields"))
            continue
        record = dict(zip(COLUMNS, cells))
        case_ids.append(record["case_id"])
        issues += validate_record(record, budgets)
    return issues + check_coverage(case_ids, [r.case_id for r in requests])


def report(issues: list[Issue]) -> None:
    by_type: dict[str, list[str]] = defaultdict(list)
    for kind, msg in issues:
        by_type[kind].append(msg)
    if not issues:
        print("validator: OK (0 errors)")
        return
    print(f"validator: {len(issues)} error(s) in {len(by_type)} type(s)")
    for kind in sorted(by_type):
        print(f"  {kind:36} {len(by_type[kind]):>5}")
        for msg in by_type[kind][:EXAMPLES_PER_TYPE]:
            print(f"      e.g. {msg}")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("output_csv", type=Path)
    ap.add_argument("--requests", type=Path, default=DATASET_DIR / "marketing_requests.csv")
    args = ap.parse_args(argv)
    issues = validate(args.output_csv, args.requests)
    report(issues)
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
