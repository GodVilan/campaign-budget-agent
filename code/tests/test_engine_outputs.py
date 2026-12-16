"""Comparisons (S16, S20), test arithmetic, refs, rationale, verifier, and the sample acceptance run."""
from __future__ import annotations

from pathlib import Path

from engine_fixtures import FakeDataset, ad, limit, req, scope

from engine.comparisons import (available_for_test_usd, delivery_days, estimated_cost_usd, fits_budget,
                                fits_deadline, language_credit, result_date, script_languages)
from engine.run import run_case
from engine.verifier import check
from evaluation.main import score_all
from evaluation.scorer import aggregate
from loaders import DATASET_DIR, AbTestArm, Dataset
from schema import Allocation, ScopeRef

TELUGU = "ఫ్లిప్‌కార్ట్‌లో కొత్తవారా? యాప్‌లో మొదటి ఆర్డర్"


def two_arm_case(reported: str, copy_2: str = "Order now.", lang_2: str = "en-US") -> FakeDataset:
    ds = FakeDataset(case_scopes=[scope("scope_1", cap=50), scope("scope_2", cap=50, language=lang_2)],
                     ads=[ad("ad_1"), ad("ad_2", copy=copy_2)])
    d1, d2 = ds.pair(1, "scope_1", "ad_1"), ds.pair(2, "scope_2", "ad_2")
    ds.ab_tests += [AbTestArm("ab-test_1", "arm_01", d1, "random", "Control copy.", "audience, spend", reported),
                    AbTestArm("ab-test_1", "arm_02", d2, "random", "Treatment copy.", "audience, spend", reported)]
    return ds


def test_s16_visible_test_is_analyzed_with_arm_numbers() -> None:
    comps = run_case(two_arm_case("2026-06-08").case()).row.comparisons_json
    assert [(c.status, c.comparison_id, c.arms) for c in comps] == [("analyzed", "ab-test_1", ["arm_01", "arm_02"])]
    assert "arm_01 (ad_1, delivery_1): cost_per_outcome 5" in (comps[0].finding or "")


def test_s16_test_reported_after_cutoff_is_not_analyzed() -> None:
    assert run_case(two_arm_case("2026-06-11").case()).row.comparisons_json == []


def test_s20_language_credit_on_when_each_arm_matches_its_audience() -> None:
    comps = run_case(two_arm_case("2026-06-08", copy_2=TELUGU, lang_2="te-IN").case()).row.comparisons_json
    assert comps[0].varied == ["copy language"]


def test_s20_language_credit_off_when_an_arm_mismatches_its_audience() -> None:
    comps = run_case(two_arm_case("2026-06-08", copy_2=TELUGU, lang_2="en-IN").case()).row.comparisons_json
    assert comps[0].varied[0].startswith("full ad")
    assert not language_credit([{"en", "es"}, {"en", "es"}], ["en-US", "es-US"])  # Latin vs Latin fails closed
    assert script_languages(TELUGU) == {"te"} and "en" in script_languages("Order now")


def test_s16_test_arithmetic() -> None:
    assert estimated_cost_usd(25, 2) == 50 and estimated_cost_usd(22, 2, 6) == 50
    assert available_for_test_usd(60) == 60 and fits_budget(50, 60) and not fits_budget(50, 30)
    assert delivery_days(15, 18) == 1 and delivery_days(24, 12) == 2
    assert result_date("2026-01-28", 1, 2) == "2026-01-31"
    assert fits_deadline("2026-01-28", 1, 2, "2026-01-31") and not fits_deadline("2026-01-28", 2, 2, "2026-01-31")


def test_refs_cite_every_eligible_scope_one_delivery_per_funded_pair_and_limits() -> None:
    ds = FakeDataset(case_scopes=[scope("scope_1", cap=0.0), scope("scope_2", cap=None)], ads=[ad("ad_1")])
    ds.pair(1, "scope_2", "ad_1")
    ds.ad_limits.append(limit("ad-limit_1", "scope_2", "ad_1"))
    ids = [r.source_id for r in run_case(ds.case()).row.evidence_refs_json]
    assert ids == ["case_t", "scope_1", "scope_2", "outcome-report_1", "secondary-report_1", "delivery_1", "ad-limit_1"]


def test_rationale_names_funded_rejected_and_unallocated() -> None:
    ds = FakeDataset(case_scopes=[scope("scope_1", cap=40)], ads=[ad("ad_1"), ad("ad_2")])
    ds.pair(1, "scope_1", "ad_1")
    ds.pair(2, "scope_1", "ad_2", num=9, den=20)
    text = run_case(ds.case()).row.rationale
    assert "Fund ad_1 in scope_1 with $40" in text and "ad_2 in scope_1 (secondary 45.0% fails <= 10)" in text
    assert "$60 of $100 stays unallocated" in text


def test_verifier_clean_on_engine_output_and_flags_bad_proposals() -> None:
    ds = FakeDataset(case_scopes=[scope("scope_1", cap=40), scope("scope_2", eligible=0, cap=50)], ads=[ad("ad_1")])
    ds.pair(1, "scope_1", "ad_1")
    ds.pair(2, "scope_2", "ad_1")
    case = ds.case()
    row = run_case(case).row
    assert check(row, case) == []
    bad = row.model_copy(deep=True)
    bad.allocations_json = [Allocation(ad_variant_id="ad_1", scope=ScopeRef(scope_id="scope_1"), allocation_usd=45),
                            Allocation(ad_variant_id="ad_1", scope=ScopeRef(scope_id="scope_2"), allocation_usd=10)]
    bad.decision_metrics_json[0].secondary.meets_limit = False
    bad.evidence_refs_json[0].source_id = "outcome-report_999999"
    kinds = {v.kind for v in check(bad, case)}
    assert {"cap_breach", "ineligible_funding", "wrong_meets_limit", "unallocated_mismatch", "unsupported_citation"} <= kinds


def test_samples_acceptance(tmp_path: Path) -> None:
    from engine.case import DataIndex
    from writer import write_output
    ds = Dataset(DATASET_DIR)
    index = DataIndex(ds)
    results = [run_case(index.case(r)) for r in ds.sample_requests]
    out = tmp_path / "samples.csv"
    write_output([r.row for r in results], out)
    flags = {n: ok for n, ok, _ in aggregate(score_all(out, DATASET_DIR / "sample_output.csv",
                                                       DATASET_DIR / "sample_marketing_requests.csv"))[0]}
    assert flags["plan_exact"] >= 36 and flags["no_fail_open"] == 37 and flags["no_breaches"] == 37
    assert all(r.trace["verifier"] == [] for r in results)


def test_refs_cite_the_delivery_of_every_cited_ad_limit() -> None:
    ds = FakeDataset(case_scopes=[scope("scope_1", cap=None)], ads=[ad("ad_1"), ad("ad_2")])
    ds.pair(1, "scope_1", "ad_1", spend=50, outcomes=10)
    ds.pair(2, "scope_1", "ad_2", spend=50, outcomes=10, num=9, den=20)          # fails the secondary, not funded
    ds.ad_limits.append(limit("ad-limit_2", "scope_1", "ad_2", max_spend=0.0))
    ids = [r.source_id for r in run_case(ds.case()).row.evidence_refs_json]
    assert "ad-limit_2" in ids and "delivery_2" in ids
    ds2 = FakeDataset(case_scopes=[scope("scope_1", cap=None)], ads=[ad("ad_2")])
    ds2.pair(2, "scope_1", "ad_2", spend=50, outcomes=10, num=9, den=20)
    assert "delivery_2" not in [r.source_id for r in run_case(ds2.case()).row.evidence_refs_json]  # no limit, unfunded
