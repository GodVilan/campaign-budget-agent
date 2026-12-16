from __future__ import annotations

from pathlib import Path

import pytest

from conftest import empty_row
from evaluation.main import score_all
from evaluation.scorer import aggregate, prf
from loaders import DATASET_DIR, Dataset
from writer import write_output

GOLD = DATASET_DIR / "sample_output.csv"
SAMPLES = DATASET_DIR / "sample_marketing_requests.csv"


def test_gold_vs_gold_is_perfect_on_every_metric() -> None:
    scores = score_all(GOLD, GOLD, SAMPLES)
    flags, counts = aggregate(scores)
    assert len(scores) == 37
    failing = [(name, ok) for name, ok, total in flags if ok != total]
    assert failing == [] and all(total == 37 for _, _, total in flags)
    for key in [k for k in counts if k.endswith(".total")]:
        assert counts[key.replace(".total", ".match")] == counts[key] > 0
    assert prf(counts) == (1.0, 1.0, 1.0)
    assert counts["evidence.unsupported"] == counts["fail_open.allocations"] == counts["breaches"] == 0


@pytest.fixture()
def baseline_samples(ds: Dataset, tmp_path: Path) -> Path:
    path = tmp_path / "baseline_samples.csv"
    write_output([empty_row(r) for r in ds.sample_requests], path)
    return path


def test_baseline_is_scored_without_breaches(baseline_samples: Path) -> None:
    flags, counts = aggregate(score_all(baseline_samples, GOLD, SAMPLES))
    table = {name: ok for name, ok, _ in flags}
    assert table["row_exact"] < 37 and table["no_breaches"] == 37 and table["no_fail_open"] == 37
    assert counts["evidence.tp"] == 0


def test_missing_prediction_row_scores_as_empty(tmp_path: Path) -> None:
    empty = tmp_path / "empty.csv"
    write_output([], empty)
    table = {name: ok for name, ok, _ in aggregate(score_all(empty, GOLD, SAMPLES))[0]}
    assert table["row_present"] == 0 and table["plan_exact"] == 0


def test_missing_metric_rows_never_match_and_empty_citations_score_zero(baseline_samples: Path) -> None:
    _, counts = aggregate(score_all(baseline_samples, GOLD, SAMPLES))
    assert all(counts[k] == 0 for k in counts if k.startswith("rows.") and k.endswith(".match"))
    assert prf(counts) == (0.0, 0.0, 0.0)
