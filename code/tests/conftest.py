"""Put code/ on sys.path so tests import modules the same way the CLIs do."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

CODE_DIR = Path(__file__).resolve().parents[1]
if str(CODE_DIR) not in sys.path:
    sys.path.insert(0, str(CODE_DIR))

from loaders import DATASET_DIR, Dataset, Request  # noqa: E402
from schema import OutputRow  # noqa: E402


@pytest.fixture(scope="session")
def ds() -> Dataset:
    return Dataset(DATASET_DIR)


def empty_row(req: Request) -> OutputRow:
    """Trivial plan used by validator/scorer tests: nothing funded, empty JSON arrays."""
    return OutputRow(case_id=req.case_id, allocations_json=[], unallocated_budget_usd=req.budget_usd,
                     decision_metrics_json=[], creative_recommendations_json=[], comparisons_json=[],
                     evidence_refs_json=[], rationale=f"Test fixture plan for {req.case_id}: nothing funded.")
