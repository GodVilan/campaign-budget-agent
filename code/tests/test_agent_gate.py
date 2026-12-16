"""Offline tests for the agent gate and assembly (no API calls)."""
from __future__ import annotations

from dataclasses import replace

import pytest
from engine_fixtures import FakeDataset, ad, limit, req, scope

from agent.gate import SourceBook, numbers_in, parse_constraints
from agent.loop import merged_comparisons, run_agent_case
from agent.tools import CaseTools
from engine.case import DataIndex
from engine.constraints import Constraints, TestPrices
from engine.run import run_case
from schema import Comparison, OutputRow

QUESTION = "Book the slot. The experiment costs $25-per-arm and must be ready by 2026-06-20."
REASON = "Signed trafficking handoff. The still must visibly show a light upper and contrasting Swoosh."


def fixture() -> tuple[FakeDataset, object]:
    ds = FakeDataset(case_scopes=[scope("scope_1", cap=None)],
                     ads=[ad("ad_1", copy="A white leather upper. A navy Swoosh on the side.")])
    ds.pair(1, "scope_1", "ad_1")
    ds.ad_limits.append(limit("ad-limit_1", "scope_1", "ad_1", max_spend=60, reason=REASON))
    return ds, ds.case(req(question=QUESTION))


def test_numbers_in_reads_hyphenated_prices() -> None:
    assert 25.0 in numbers_in("$25-per-arm minimum") and 22.0 in numbers_in("$22 per qualifying unit")


def test_quote_must_be_verbatim_in_its_source() -> None:
    _, case = fixture()
    book = SourceBook(case, "")
    good = {"price_per_arm": 25, "quote": "costs $25-per-arm", "source_id": "case_t"}
    bad = {"price_per_arm": 25, "quote": "costs 25 dollars per arm", "source_id": "case_t"}
    assert parse_constraints({"test_prices": good}, book)[0].test_prices is not None
    c, rejected, _ = parse_constraints({"test_prices": bad}, book)
    assert c.test_prices is None and "not found verbatim" in rejected[0]


FIT = {"ad_id": "ad_1", "scope_id": "scope_1", "fit": True, "source_id": "ad-limit_1",
       "quote": "The still must visibly show a light upper and contrasting Swoosh."}


STILL = ("A single studio still with no timestamps. **Products:** A white leather upper with a navy Swoosh on the side, "
         "shown in profile.")
VIDEO = ("**00:20.7:** The shoe turns to show a white leather upper. **Not shown in any frame:** a navy Swoosh. "
         "The 00:00.0 to 00:20.7 interval was not sampled, so its contents are unknown.")


def media_tools(monkeypatch: pytest.MonkeyPatch, description: str) -> CaseTools:
    import agent.rules as rules_mod
    import agent.tools as tools_mod
    fake = lambda llm, path, bounds: {"description": description}  # noqa: E731
    monkeypatch.setattr(rules_mod, "describe_media", fake)
    monkeypatch.setattr(tools_mod, "describe_media", fake)
    ds = FakeDataset(case_scopes=[scope("scope_1", cap=None)],
                     ads=[replace(ad("ad_1", copy="A white leather upper. A navy Swoosh on the side."), media_path="media/x/shoe.jpg")])
    ds.pair(1, "scope_1", "ad_1")
    ds.ad_limits.append(limit("ad-limit_1", "scope_1", "ad_1", max_spend=60, reason=REASON))
    tools = CaseTools(ds.case(req(question=QUESTION)), DataIndex(ds), None)  # type: ignore[arg-type]
    tools.t_inspect_creative("ad_1")
    return tools


def fit_with(upper: str, swoosh: str) -> dict:
    return {**FIT, "clause_evidence": [{"clause": "The still must visibly show a light upper", "evidence_quote": upper},
                                       {"clause": "contrasting Swoosh", "evidence_quote": swoosh}]}


def test_fit_true_needs_inspection_and_an_observation_per_clause(monkeypatch: pytest.MonkeyPatch) -> None:
    ds, case = fixture()
    tools = CaseTools(case, DataIndex(ds), None)  # type: ignore[arg-type]
    c, rejected, _, ep = tools.plan_under({"creative_fit": [fit_with("A white leather upper", "a navy Swoosh")]})
    assert rejected and not ep.decision.funded                      # not inspected yet -> rejected, still withheld
    tools = media_tools(monkeypatch, STILL)
    c, rejected, acc, ep = tools.plan_under({"creative_fit": [fit_with("A white leather upper", "a navy Swoosh on the side")]})
    assert not rejected and not acc["fit_downgraded"] and [f.amount for f in ep.decision.funded] == [60]


def test_copy_only_observation_cannot_show_a_visual_clause(monkeypatch: pytest.MonkeyPatch) -> None:
    tools = media_tools(monkeypatch, STILL)
    copy_only = fit_with("A white leather upper.", "A navy Swoosh on the side.")   # both lines are the ad's copy
    c, rejected, acc, ep = tools.plan_under({"creative_fit": [copy_only]})
    assert not rejected and c.creative_fit == {("ad_1", "scope_1"): False} and not ep.decision.funded
    assert "needs a media observation" in acc["fit_downgraded"][0]


def test_observation_outside_the_sampled_frames_fails(monkeypatch: pytest.MonkeyPatch) -> None:
    tools = media_tools(monkeypatch, VIDEO)
    unsampled = fit_with("The shoe turns to show a white leather upper", "a navy Swoosh")    # from "Not shown in any frame"
    c, _, acc, ep = tools.plan_under({"creative_fit": [unsampled]})
    assert c.creative_fit == {("ad_1", "scope_1"): False} and not ep.decision.funded
    assert "contrasting Swoosh (needs a media observation)" in acc["fit_downgraded"][0]
    assert "light upper (needs" not in acc["fit_downgraded"][0]                 # the timestamped frame observation counts


def test_fit_true_missing_a_clause_observation_becomes_fit_false() -> None:
    ds, case = fixture()
    tools = CaseTools(case, DataIndex(ds), None)  # type: ignore[arg-type]
    tools.t_inspect_creative("ad_1")
    upper_only = {**FIT, "clause_evidence": [{"clause": "The still must visibly show a light upper",
                                              "evidence_quote": "A white leather upper."}]}
    c, rejected, acc, ep = tools.plan_under({"creative_fit": [upper_only]})
    assert not rejected and c.creative_fit == {("ad_1", "scope_1"): False} and not ep.decision.funded
    assert "contrasting Swoosh" in acc["fit_downgraded"][0]
    partial_quote = {**FIT, "quote": "show a light upper", "evidence_quote": "A white leather upper."}
    c, _, acc, _ = tools.plan_under({"creative_fit": [partial_quote]})
    assert c.creative_fit == {("ad_1", "scope_1"): False} and "whole sentences" in acc["fit_downgraded"][0]


def submission(**extra: object) -> dict:
    return {"constraints": {}, "rationale": "Fund the only passing pair within its limit.", **extra}


def test_submission_without_metric_rows_yields_engine_rows() -> None:
    from agent.loop import gate
    ds, case = fixture()
    ds.ad_limits[0] = limit("ad-limit_1", "scope_1", "ad_1", max_spend=60, reason="Current approved ceiling.")
    case = ds.case(req(question=QUESTION))
    tools = CaseTools(case, DataIndex(ds), None)  # type: ignore[arg-type]
    row, diffs, *_ = gate(tools, submission())
    engine = run_case(case).row
    assert diffs == [] and row is not None
    assert row.decision_metrics_json == engine.decision_metrics_json and row.allocations_json == engine.allocations_json


def test_agent_cannot_alter_engine_owned_fields() -> None:
    from agent.loop import gate
    ds, case = fixture()
    ds.ad_limits[0] = limit("ad-limit_1", "scope_1", "ad_1", max_spend=60, reason="Current approved ceiling.")
    case = ds.case(req(question=QUESTION))
    tools = CaseTools(case, DataIndex(ds), None)  # type: ignore[arg-type]
    forged = submission(allocations_json=[{"ad_variant_id": "ad_1", "scope": {"scope_id": "scope_1"}, "allocation_usd": 99}],
                        unallocated_budget_usd=1, decision_metrics_json=[])
    row, diffs, _, _, acc = gate(tools, forged)
    assert row is not None and [a.allocation_usd for a in row.allocations_json] == [60] and row.unallocated_budget_usd == 40
    assert len(row.decision_metrics_json) == 1
    assert acc["ignored_fields"] == ["allocations_json", "decision_metrics_json", "unallocated_budget_usd"]


def test_fit_false_withholds_an_unflagged_pair() -> None:
    ds, case = fixture()
    ds.ad_limits[0] = limit("ad-limit_1", "scope_1", "ad_1", max_spend=60, reason="Current approved ceiling.")
    case = ds.case(req(question=QUESTION))
    tools = CaseTools(case, DataIndex(ds), None)  # type: ignore[arg-type]
    item = {"ad_id": "ad_1", "scope_id": "scope_1", "fit": False, "quote": "Current approved ceiling.", "source_id": "ad-limit_1"}
    assert not tools.plan_under({"creative_fit": [item]})[3].decision.funded


def test_proposed_test_fields_only_with_prices_and_never_null() -> None:
    ds, case = fixture()
    tools = CaseTools(case, DataIndex(ds), None)  # type: ignore[arg-type]
    proposed = Comparison(status="proposed", comparison_id=None, arms=["a", "b"], varied=["x"], held_fixed=["y"],
                          decision_rule="Switch if cheaper and the limit holds.", estimated_cost_usd=10, fits_budget=True)
    plain = merged_comparisons([proposed], tools, Constraints(), 40.0)[0]
    assert plain.comparison_id is None and "estimated_cost_usd" not in plain.model_dump(exclude_unset=True)
    priced = merged_comparisons([proposed], tools, Constraints(test_prices=TestPrices(25.0)), 40.0)[0]
    assert (priced.estimated_cost_usd, priced.available_for_test_usd, priced.fits_budget) == (50.0, 40.0, False)


def test_keyless_run_falls_back_to_engine_plan() -> None:
    ds, case = fixture()
    row, trace = run_agent_case(case, DataIndex(ds), None)  # type: ignore[arg-type]
    assert isinstance(row, OutputRow) and row == run_case(case).row and trace["fallback_reason"].startswith("no_api_key")


def test_note_on_a_non_decision_report_is_quotable() -> None:
    from loaders import OutcomeReport
    ds, _ = fixture()
    ds.outcome_reports.append(OutcomeReport("outcome-report_77", "delivery_1", "dashboard_display_count", "funnel", 40,
                                            "2026-06-05", None, "Dashboard placeholder. The signed report controls."))
    case = ds.case(req(question=QUESTION))
    tools = CaseTools(case, DataIndex(ds), None)  # type: ignore[arg-type]
    item = {"report_id": "outcome-report_77", "class": "placeholder", "quote": "Dashboard placeholder.",
            "source_id": "outcome-report_77"}
    c, rejected, _, ep = tools.plan_under({"measurement_class": [item]})
    assert not rejected and c.measurement_class == {"outcome-report_77": "placeholder"}
    assert ep.rows[("ad_1", "scope_1")].qualifying_outcomes == 10  # decision event untouched


def test_test_timing_cannot_come_from_the_brief() -> None:
    _, case = fixture()
    book = SourceBook(case, "Decision deadline Within 48 hours of the reporting cutoff.")
    timing = {"start": "2026-06-10", "delivery_days": 1, "review_days": 2, "deadline": "2026-06-12",
              "quote": "Within 48 hours of the reporting cutoff.", "source_id": "campaign_t"}
    c, rejected, _ = parse_constraints({"test_result_date": timing}, book)
    assert c.test_timing is None and "not campaign_t" in rejected[0]
    from_question = {**timing, "quote": "must be ready by 2026-06-20", "source_id": "case_t", "deadline": "2026-06-20"}
    assert parse_constraints({"test_result_date": from_question}, book)[0].test_timing is not None


TWO_RULES = ("Signed trafficking handoff. The still must visibly show a light upper and contrasting Swoosh. "
             "A plain product shot cannot fill this slot.")


def test_fit_true_quote_must_keep_every_requirement_sentence(monkeypatch: pytest.MonkeyPatch) -> None:
    tools = media_tools(monkeypatch, STILL + " **Scene:** A runner mid-stride wears the shoe on a city street.")
    lim = [l for rows in tools.case.limits.values() for l in rows][0]
    tools.case.limits[(lim.ad_id, lim.scope_id)] = [replace(lim, reason=TWO_RULES)]
    short = fit_with("A white leather upper", "a navy Swoosh on the side")      # leaves out the second requirement
    c, _, acc, ep = tools.plan_under({"creative_fit": [short]})
    assert c.creative_fit == {("ad_1", "scope_1"): False} and not ep.decision.funded
    assert "A plain product shot cannot fill this slot" in acc["fit_downgraded"][0]
    full = {**short, "quote": "The still must visibly show a light upper and contrasting Swoosh. A plain product shot "
                              "cannot fill this slot.",
            "clause_evidence": short["clause_evidence"] + [{"clause": "A plain product shot cannot fill this slot",
                                                            "evidence_quote": "A runner mid-stride wears the shoe"}]}
    c, rejected, acc, ep = tools.plan_under({"creative_fit": [full]})              # the marker sentence is not required
    assert not rejected and not acc["fit_downgraded"] and [f.amount for f in ep.decision.funded] == [60]
