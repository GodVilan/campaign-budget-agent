"""One firing and one non-firing case per engine rule (S3-S20), plus the custom P2 cases."""
from __future__ import annotations

from engine_fixtures import FakeDataset, ad, limit, req, scope

from engine.metrics import evidence_by_pair, metric_rows
from engine.run import run_case
from loaders import OutcomeReport


def base(cap: float | None = None, eligible: int = 1) -> FakeDataset:
    ds = FakeDataset(case_scopes=[scope("scope_1", eligible=eligible, cap=cap)], ads=[ad("ad_1"), ad("ad_2")])
    return ds


def allocations(ds: FakeDataset, **kw: object) -> dict[tuple[str, str], float]:
    row = run_case(ds.case(req(**kw))).row
    return {(a.ad_variant_id, a.scope.scope_id): a.allocation_usd for a in row.allocations_json}


# --- S3 metric rows ---
def test_s3_eligible_pair_gets_a_row_and_ineligible_does_not() -> None:
    ds = base()
    ds.case_scopes.append(scope("scope_2", eligible=0, cap=50))
    ds.pair(1, "scope_1", "ad_1")
    ds.pair(2, "scope_2", "ad_1")
    rows = run_case(ds.case()).row.decision_metrics_json
    assert [(m.ad_variant_id, m.scope.scope_id) for m in rows] == [("ad_1", "scope_1")]


def test_s3_peer_ad_never_gets_a_row() -> None:
    ds = base()
    ds.ads.append(ad("ad_peer", source="peer"))
    ds.pair(1, "scope_1", "ad_peer")
    assert run_case(ds.case()).row.decision_metrics_json == []


# --- S4 latest snapshot and pooling ---
def test_s4_later_snapshot_supersedes_and_post_cutoff_is_ignored() -> None:
    ds = base()
    did = ds.pair(1, "scope_1", "ad_1", outcomes=10)
    ds.outcome_reports.append(OutcomeReport("outcome-report_9", did, "order", "outcome", 5, "2026-06-08", None, None))
    ds.outcome_reports.append(OutcomeReport("outcome-report_10", did, "order", "outcome", 1, "2026-06-11", None, None))
    row = run_case(ds.case()).row.decision_metrics_json[0]
    assert row.qualifying_outcomes == 5 and row.primary.value == 10.0


def test_s4_pair_pools_its_deliveries() -> None:
    ds = base()
    ds.pair(1, "scope_1", "ad_1", spend=40, outcomes=4, num=1, den=10)
    ds.pair(2, "scope_1", "ad_1", spend=60, outcomes=6, num=1, den=10)
    row = run_case(ds.case()).row.decision_metrics_json[0]
    assert (row.spend_usd, row.qualifying_outcomes, row.primary.value, row.secondary.value) == (100, 10, 10.0, 10.0)


# --- S5 pending / S6 unavailable / S7 windows ---
def test_s5_pending_secondary_has_null_value_and_meets() -> None:
    ds = base()
    ds.pair(1, "scope_1", "ad_1", num=None, den=20, sec_settles="2026-06-12")
    sec = run_case(ds.case()).row.decision_metrics_json[0].secondary
    assert (sec.status, sec.value, sec.meets_limit) == ("pending", None, None)


def test_s5_settled_secondary_is_confirmed() -> None:
    ds = base()
    ds.pair(1, "scope_1", "ad_1", num=1, den=20)
    sec = run_case(ds.case()).row.decision_metrics_json[0].secondary
    assert (sec.status, sec.value, sec.meets_limit) == ("confirmed", 5.0, True)


def test_s6_missing_report_or_zero_denominator_is_unavailable() -> None:
    ds = base()
    ds.pair(1, "scope_1", "ad_1", num=0, den=0)
    ds.pair(2, "scope_1", "ad_2")
    ds.outcome_reports = [r for r in ds.outcome_reports if r.delivery_id != "delivery_2"]
    rows = {m.ad_variant_id: m for m in run_case(ds.case()).row.decision_metrics_json}
    assert rows["ad_1"].secondary.status == "unavailable" and rows["ad_2"].primary.status == "unavailable"


def test_s7_window_days_never_sets_status() -> None:
    ds = base()
    ds.pair(1, "scope_1", "ad_1", window=1)
    assert run_case(ds.case()).row.decision_metrics_json[0].secondary.status == "confirmed"


# --- S9 / S10 formulas ---
def test_s9_formulas_per_objective() -> None:
    ds = base()
    ds.pair(1, "scope_1", "ad_1", spend=50, outcomes=10)
    case = ds.case(req(objective="net_value", outcome_value_usd=8.0, incentive_cost_usd=1.0))
    assert metric_rows(case, evidence_by_pair(case))[("ad_1", "scope_1")].primary.value == 20.0  # 10*(8-1)-50
    case = ds.case(req(objective="max_confirmed_outcomes"))
    row = metric_rows(case, evidence_by_pair(case))[("ad_1", "scope_1")]
    assert (row.primary.value, row.primary.unit) == (10.0, "count")


def test_s10_net_value_without_value_is_unavailable_unless_per_ad_value() -> None:
    ds = base()
    ds.pair(1, "scope_1", "ad_1", spend=50, outcomes=10)
    case = ds.case(req(objective="net_value"))
    ev = evidence_by_pair(case)
    assert metric_rows(case, ev)[("ad_1", "scope_1")].primary.status == "unavailable"
    assert metric_rows(case, ev, {"ad_1": 6.0})[("ad_1", "scope_1")].primary.value == 10.0


# --- S11 greedy ranking and ties ---
def test_s11_cheapest_first_and_multi_ad_fill_within_scope_cap() -> None:
    ds = base(cap=90)
    ds.pair(1, "scope_1", "ad_1", spend=50, outcomes=10)   # $5
    ds.pair(2, "scope_1", "ad_2", spend=60, outcomes=10)   # $6
    ds.ad_limits.append(limit("ad-limit_1", "scope_1", "ad_1", max_spend=30))
    assert allocations(ds) == {("ad_1", "scope_1"): 30, ("ad_2", "scope_1"): 60}


def test_s11_failing_secondary_is_not_funded() -> None:
    ds = base(cap=90)
    ds.pair(1, "scope_1", "ad_1", spend=50, outcomes=10, num=5, den=20)  # 25% fails <= 10
    assert allocations(ds) == {}


def test_s11_tie_broken_by_more_outcomes_then_logged() -> None:
    ds = FakeDataset(case_scopes=[scope("scope_1", cap=40), scope("scope_2", cap=40)], ads=[ad("ad_1"), ad("ad_2")])
    ds.pair(1, "scope_1", "ad_1", spend=50, outcomes=10)
    ds.pair(2, "scope_2", "ad_2", spend=100, outcomes=20)
    result = run_case(ds.case(req(budget_usd=50)))
    assert [f.key for f in result.decision.funded] == [("ad_2", "scope_2"), ("ad_1", "scope_1")]
    assert result.decision.ties and result.trace["rules_fired"]["S11-tie"]


def test_s11_no_tie_when_values_differ() -> None:
    ds = FakeDataset(case_scopes=[scope("scope_1", cap=40), scope("scope_2", cap=40)], ads=[ad("ad_1"), ad("ad_2")])
    ds.pair(1, "scope_1", "ad_1", spend=50, outcomes=10)
    ds.pair(2, "scope_2", "ad_2", spend=90, outcomes=20)
    assert run_case(ds.case()).decision.ties == []


# --- S12 scope caps (custom cases) ---
def test_s12_null_cap_with_60_limit_funds_60() -> None:
    ds = base(cap=None)
    ds.pair(1, "scope_1", "ad_1")
    ds.ad_limits.append(limit("ad-limit_1", "scope_1", "ad_1", max_spend=60))
    assert allocations(ds) == {("ad_1", "scope_1"): 60}


def test_s12_null_cap_without_limit_takes_budget_left() -> None:
    ds = base(cap=None)
    ds.pair(1, "scope_1", "ad_1")
    assert allocations(ds, budget_usd=135.0) == {("ad_1", "scope_1"): 135}


def test_s12_zero_cap_funds_nothing() -> None:
    ds = base(cap=0.0)
    ds.pair(1, "scope_1", "ad_1")
    assert allocations(ds) == {}


def test_s12_null_cap_with_pending_secondary_funds_nothing() -> None:
    ds = base(cap=None)
    ds.pair(1, "scope_1", "ad_1", num=None, sec_settles="2026-06-15")
    assert allocations(ds) == {}


# --- S13 ad limits ---
def test_s13_limit_not_yet_in_force_blocks_and_flags() -> None:
    ds = base(cap=None)
    ds.pair(1, "scope_1", "ad_1")
    ds.ad_limits.append(limit("ad-limit_1", "scope_1", "ad_1", max_spend=80, effective="2026-06-20"))
    result = run_case(ds.case())
    assert result.row.allocations_json == [] and result.trace["flags"] == {"ad_1@scope_1": ["no_limit_in_force"]}


def test_s13_older_in_force_revision_applies_over_future_one() -> None:
    ds = base(cap=None)
    ds.pair(1, "scope_1", "ad_1")
    ds.ad_limits += [limit("ad-limit_1", "scope_1", "ad_1", max_spend=40),
                     limit("ad-limit_2", "scope_1", "ad_1", max_spend=90, effective="2026-06-20", reported="2026-06-09")]
    assert allocations(ds) == {("ad_1", "scope_1"): 40}


def test_s13_capacity_limit_binds() -> None:
    ds = base(cap=None)
    ds.pair(1, "scope_1", "ad_1", spend=50, outcomes=10)  # $5 per outcome
    ds.ad_limits.append(limit("ad-limit_1", "scope_1", "ad_1", max_spend=80, capacity=7))
    result = run_case(ds.case())
    assert allocations(ds) == {("ad_1", "scope_1"): 35} and result.decision.funded[0].binding == "capacity"


def test_s13_zero_limit_skips_ad_and_next_fills() -> None:
    ds = base(cap=70)
    ds.pair(1, "scope_1", "ad_1", spend=30, outcomes=10)
    ds.pair(2, "scope_1", "ad_2", spend=50, outcomes=10)
    ds.ad_limits += [limit("ad-limit_1", "scope_1", "ad_1", max_spend=0), limit("ad-limit_2", "scope_1", "ad_2", max_spend=50)]
    assert allocations(ds) == {("ad_2", "scope_1"): 50}


# --- S17 budget 0 ---
def test_s17_budget_zero_allocates_nothing_but_keeps_rows() -> None:
    ds = base(cap=None)
    ds.pair(1, "scope_1", "ad_1")
    row = run_case(ds.case(req(budget_usd=0.0))).row
    assert row.allocations_json == [] and row.unallocated_budget_usd == 0 and len(row.decision_metrics_json) == 1


def test_s17_positive_budget_funds() -> None:
    ds = base(cap=None)
    ds.pair(1, "scope_1", "ad_1")
    assert allocations(ds, budget_usd=10.0) == {("ad_1", "scope_1"): 10}


# --- S18 creative-fit requirement ---
def test_s18_creative_requirement_blocks_and_flags() -> None:
    ds = base(cap=None)
    ds.pair(1, "scope_1", "ad_1")
    ds.ad_limits.append(limit("ad-limit_1", "scope_1", "ad_1", reason="Signed trafficking handoff. The slot requires the "
                              "pickup-time selector to be visible in the opening second."))
    result = run_case(ds.case())
    assert result.row.allocations_json == [] and result.trace["flags"] == {"ad_1@scope_1": ["fit_unverified"]}


def test_s18_plain_ceiling_reason_is_fundable() -> None:
    ds = base(cap=None)
    ds.pair(1, "scope_1", "ad_1")
    ds.ad_limits.append(limit("ad-limit_1", "scope_1", "ad_1", reason="Current approved ceiling for this delivery line."))
    assert allocations(ds) == {("ad_1", "scope_1"): 60}
