"""p3.6 gate rules: asks must be answered; creative entries on the client's own ad with a real reference."""
from __future__ import annotations

from typing import Any

import pytest
from engine_fixtures import FakeDataset, ad, limit, req, scope

from agent.loop import gate
from agent.rules import check_asks, creative_violations
from agent.tools import CaseTools
from engine.case import DataIndex
from engine.run import run_case
from loaders import Dataset
from schema import Comparison, CreativeRec, EvidenceRef

QUESTION = "Book the slot. Propose a test. The experiment costs $25-per-arm and must be ready by 2026-06-20."
PROPOSED = {"status": "proposed", "comparison_id": None, "arms": ["a", "b"], "varied": ["opening"], "held_fixed": ["copy"],
            "decision_rule": "Switch if cheaper and the limit holds."}


@pytest.fixture(scope="module")
def fake_tools() -> CaseTools:
    ds = FakeDataset(case_scopes=[scope("scope_1", cap=None)], ads=[ad("ad_1"), ad("ad_9", source="peer")])
    ds.pair(1, "scope_1", "ad_1")
    ds.ad_limits.append(limit("ad-limit_1", "scope_1", "ad_1", reason="Current approved ceiling."))
    return CaseTools(ds.case(req(question=QUESTION)), DataIndex(ds), None)  # type: ignore[arg-type]


def row_with(tools: CaseTools, **upd: Any) -> Any:
    return run_case(tools.case).row.model_copy(update=upd)


def kinds(diffs: list[str]) -> list[str]:
    return [d.split(":")[0] for d in diffs]


def test_test_ask_needs_a_proposed_comparison(fake_tools: CaseTools) -> None:
    ask = [{"kind": "test", "quote": "Propose a test."}]
    assert check_asks(fake_tools, ask, row_with(fake_tools))[0] == ["ask_unanswered: test asked but no proposed comparison"]
    assert check_asks(fake_tools, ask, row_with(fake_tools, comparisons_json=[Comparison(**PROPOSED)]))[0] == []


def test_prices_and_result_date_asks_need_engine_fields(fake_tools: CaseTools) -> None:
    asks = [{"kind": "prices", "quote": "$25-per-arm"}, {"kind": "result_date", "quote": "ready by 2026-06-20"}]
    bare = row_with(fake_tools, comparisons_json=[Comparison(**PROPOSED)])
    assert kinds(check_asks(fake_tools, asks, bare)[0]) == ["ask_unanswered", "ask_unanswered"]
    full = row_with(fake_tools, comparisons_json=[Comparison(**PROPOSED, estimated_cost_usd=50, available_for_test_usd=40,
                                                             fits_budget=False, fits_deadline=True)])
    assert check_asks(fake_tools, asks, full)[0] == []


def test_records_ask_needs_every_id_cited_and_quotes_are_verbatim(fake_tools: CaseTools) -> None:
    ask = [{"kind": "records", "quote": "Book the slot.", "ids": ["delivery_1"]}]
    base = row_with(fake_tools)
    cited = base.model_copy(update={"evidence_refs_json": [r for r in base.evidence_refs_json if r.source_id != "delivery_1"]})
    assert "not cited" in check_asks(fake_tools, ask, cited)[0][0]
    assert check_asks(fake_tools, ask, base.model_copy(update={"evidence_refs_json": base.evidence_refs_json +
                                                               [EvidenceRef(source_id="delivery_1", detail="x")]}))[0] == []
    diffs, accepted = check_asks(fake_tools, [{"kind": "test", "quote": "Please run an experiment"}], base)
    assert diffs[0].startswith("ask_rejected") and accepted == []


@pytest.fixture(scope="module")
def real_tools() -> CaseTools:
    ds = Dataset()
    r = next(x for x in ds.sample_requests if x.case_id == "case_01")
    ix = DataIndex(ds)
    return CaseTools(ix.case(r), ix, None)


def creative(tools: CaseTools, **rec: Any) -> list[tuple[int, str]]:
    base = {"ad_variant_id": "ad_13", "element": "opening", "proposed_change": "Open on the phone shot."}
    row = run_case(tools.case).row.model_copy(update={"comparisons_json": [Comparison(**PROPOSED)],
                                                      "creative_recommendations_json": [CreativeRec(**{**base, **rec})]})
    return creative_violations(tools, row)


def test_creative_reference_must_exist_in_the_ad(real_tools: CaseTools) -> None:
    assert creative(real_tools, reference="00:03-00:04") == []
    assert creative(real_tools, reference="On a tight break? Order in the Starbucks app") == []
    assert creative(real_tools, reference=None) == []
    assert "timestamp outside" in creative(real_tools, reference="09:30-09:35")[0][1]
    assert "not a timestamp" in creative(real_tools, reference="08:00-11:00 is not used; see the price frame")[0][1]


def test_creative_must_be_on_the_clients_own_ad_and_follow_a_test(real_tools: CaseTools) -> None:
    assert "not one of this case's own campaign ads" in creative(real_tools, ad_variant_id="ad_17", reference=None)[0][1]
    assert "not one of this case's own campaign ads" in creative(real_tools, ad_variant_id=None, reference=None)[0][1]
    row = run_case(real_tools.case).row.model_copy(update={"creative_recommendations_json": [
        CreativeRec(ad_variant_id="ad_13", element="opening", proposed_change="x")]})
    assert creative_violations(real_tools, row)[0] == (-1, "creative recommendation without a proposed test")


def test_creative_gets_one_repair_then_is_dropped(real_tools: CaseTools) -> None:
    raw = {"asks": [], "constraints": {}, "rationale": "Keep the plan.", "comparisons": [PROPOSED],
           "creative_recommendations": [{"ad_variant_id": "ad_17", "element": "opening", "proposed_change": "x"}]}
    row, diffs, *_ = gate(real_tools, raw)
    assert row is None and diffs[0].startswith("creative_rejected")
    row, diffs, _, _, acc = gate(real_tools, raw, creative_repair_used=True)
    assert row is not None and row.creative_recommendations_json == [] and acc["creative_dropped"]


def test_image_detail_must_share_content_words_with_the_description(real_tools: CaseTools) -> None:
    from agent.media import describe_media
    desc = describe_media(None, real_tools.case.ads["ad_13"].media_path, []).get("description") or ""
    if not desc:
        pytest.skip("no cached media description for ad_13")
    first = desc.split(". ")[0][:150]
    assert creative(real_tools, reference=first) == []
    assert creative(real_tools, reference="A spaceship lands beside a volcano at night.")


def test_dropped_creative_is_recorded_in_the_trace(real_tools: CaseTools) -> None:
    from agent.loop import AgentTrace, Session, handle_submit
    session = Session(real_tools, None, AgentTrace(), run_case(real_tools.case).row, 0.0)  # type: ignore[arg-type]
    bad = {"input": {"asks": [], "constraints": {}, "rationale": "Keep the plan.", "comparisons": [PROPOSED],
                     "creative_recommendations": [{"ad_variant_id": "ad_17", "element": "opening", "proposed_change": "x"}]}}
    assert handle_submit(session, bad)["accepted"] is False and session.trace.field_dropped == []
    assert handle_submit(session, bad)["accepted"] is True
    assert session.final is not None and session.final.creative_recommendations_json == []
    assert session.trace.field_dropped[0]["field"] == "creative_recommendations_json"
    assert "own campaign ads" in session.trace.field_dropped[0]["reason"]


# ---- rationale gate (grounding): fake case funds ad_1@scope_1 $100 at $5.00/order, 5% rate, spend $50, 10 orders ----

def problems_for(tools: CaseTools, rationale: str, extra: list[EvidenceRef] | None = None,
                 drop: str | None = None) -> list[str]:
    from agent.rules import rationale_problems
    row = row_with(tools, rationale=rationale)
    refs = [r for r in row.evidence_refs_json if r.source_id != drop] + (extra or [])
    engine = {r.source_id for r in row.evidence_refs_json}
    return rationale_problems(tools, row.model_copy(update={"evidence_refs_json": refs}), engine)


def test_rationale_length_is_one_to_four_sentences_and_300_chars(fake_tools: CaseTools) -> None:
    assert problems_for(fake_tools, "Fund ad_1. It costs $5. The rate is 5%. Nothing is left.") == []
    assert "5 sentences" in problems_for(fake_tools, "Fund ad_1. It costs $5. The rate is 5%. Nothing is left. Done.")[0]
    assert "characters" in problems_for(fake_tools, "Fund ad_1 " + "and keep it " * 30 + ".")[0]


def test_rationale_numbers_must_match_the_row_request_or_cited_records(fake_tools: CaseTools) -> None:
    assert problems_for(fake_tools, "Put $100.00 on ad_1: $5.0 per order, 5% failures, 10 orders for $50 by 2026-06-12.") == []
    bad = problems_for(fake_tools, "Put $100 on ad_1 at $7.25 per order.")
    assert len(bad) == 1 and "['7.25']" in bad[0]
    assert problems_for(fake_tools, "delivery_1 had 1000 impressions.") == []          # value of a cited record
    uncited = problems_for(fake_tools, "delivery_1 had 1000 impressions.", drop="delivery_1")
    assert any("['1000']" in p for p in uncited) and any("['delivery_1']" in p for p in uncited)


def test_agent_written_details_are_checked_engine_details_are_not(fake_tools: CaseTools) -> None:
    extra = [EvidenceRef(source_id="ad_9", detail="Peer ad that spent $42.")]
    assert "detail ad_9" in problems_for(fake_tools, "Fund ad_1.", extra)[0]
    assert problems_for(fake_tools, "Fund ad_1.", [EvidenceRef(source_id="ad_9", detail="Peer ad, not ours.")]) == []
    assert problems_for(fake_tools, "Fund ad_1.") == []          # engine-written details (delivery spend, dates) not re-checked


def test_rationale_ids_must_be_cited_or_in_the_plan_rows(fake_tools: CaseTools) -> None:
    assert problems_for(fake_tools, "Fund ad_1's scope_1 placement.") == []               # pair in the plan rows
    bad = problems_for(fake_tools, "Fund ad_1, not the peer ad_9.")
    assert len(bad) == 1 and "['ad_9']" in bad[0]
    assert problems_for(fake_tools, "Fund ad_1, not the peer ad_9.", [EvidenceRef(source_id="ad_9", detail="Peer ad.")]) == []


def test_rationale_gets_one_repair_then_is_kept_and_flagged(fake_tools: CaseTools) -> None:
    from agent.loop import AgentTrace, Session, handle_submit
    session = Session(fake_tools, None, AgentTrace(), run_case(fake_tools.case).row, 0.0)  # type: ignore[arg-type]
    sub = {"input": {"asks": [], "constraints": {}, "rationale": "Fund ad_1 at $7.25 per order."}}
    first = handle_submit(session, sub)
    assert first["accepted"] is False and any(d.startswith("rationale_rejected") for d in first["diffs"])
    assert handle_submit(session, sub)["accepted"] is True
    assert session.final is not None and session.final.rationale == "Fund ad_1 at $7.25 per order."
    assert session.trace.rationale_rejections == 1 and "7.25" in session.trace.rationale_unchecked[0]


def test_rationale_numbers_may_be_derived_in_one_step_from_the_plan(fake_tools: CaseTools) -> None:
    # plan values: $100 funded, $50 spend, 10 orders, 5% rate (1/20), 10% limit
    assert problems_for(fake_tools, "ad_1 has 5 points of room under the limit and $45 more than its cost.") == []   # 10-5, 50-5
    assert problems_for(fake_tools, "ad_1 returns 0.2 orders per dollar; one more failure puts it at 10%.") == []    # 10/50, 2/20
    bad = problems_for(fake_tools, "ad_1 would bring 500 orders, or 37.5 per dollar.")                                 # 5*100, made up
    assert len(bad) == 1 and "'500'" in bad[0] and "'37.5'" in bad[0]
