"""Each evaluator check fires on a crafted bad case and passes on a good one (case_01, offline)."""
from __future__ import annotations

import copy
from typing import Any, Callable

import pytest

from engine.case import DataIndex
from engine.run import run_case
from evaluation import verdicts as V
from evaluation.recompute import EvalData
from loaders import Dataset
from schema import COLUMNS
from writer import row_cells

GOOD_TRACE = {"agent": {"accepted": True, "tool_calls": [{"step": 1, "name": "get_case", "args": {}}],
                        "accepted_constraints": {}}}


@pytest.fixture(scope="module")
def base() -> tuple[Any, dict[str, str], EvalData]:
    ds = Dataset()
    req = next(r for r in ds.sample_requests if r.case_id == "case_01")
    rec = dict(zip(COLUMNS, row_cells(run_case(DataIndex(ds).case(req)).row)))
    return req, rec, EvalData(ds)


def view(base: tuple, mutate: Callable[[dict[str, Any], dict[str, Any]], None] | None = None) -> V.CaseView:
    req, rec, data = base
    v = V.build_view(req, rec, copy.deepcopy(GOOD_TRACE), data)
    if mutate:
        mutate(v.row, v.agent)
        v.accepted = v.agent.get("accepted_constraints") or {}
    return v


def test_good_case_has_no_failures(base: tuple) -> None:
    result = V.evaluate(view(base))
    assert result["verdict"] in ("PASS", "FLAG") and not any(result["failed"].values())


def set_trace(key: str, value: Any) -> Callable[[dict, dict], None]:
    return lambda row, agent: agent.__setitem__(key, value)


def add_ref(sid: str) -> Callable[[dict, dict], None]:
    return lambda row, agent: row["evidence_refs_json"].append({"source_id": sid, "detail": "x"})


def drop_scope(row: dict, agent: dict) -> None:
    row["evidence_refs_json"] = [e for e in row["evidence_refs_json"] if e["source_id"] != "scope_29"]


def bump_metric(row: dict, agent: dict) -> None:
    row["decision_metrics_json"][0]["primary"]["value"] = 1.23


def strip_finding(row: dict, agent: dict) -> None:
    row["comparisons_json"][0]["finding"] = "The video arm did better."


PROPOSED = {"status": "proposed", "comparison_id": None, "arms": ["a", "b"], "varied": ["opening"], "held_fixed": ["copy"],
            "decision_rule": "Switch if cheaper and the limit holds."}
PRICES = {"price_per_arm": 25, "arms": 2, "one_time_fees": 0, "quote": "x", "source_id": "case_01"}


def cost_without_prices(row: dict, agent: dict) -> None:
    row["comparisons_json"].append({**PROPOSED, "estimated_cost_usd": 50, "available_for_test_usd": 15, "fits_budget": False})


def ask_without_test(row: dict, agent: dict) -> None:
    agent["accepted_constraints"] = {"test_prices": PRICES}


def priced_test(row: dict, agent: dict) -> None:
    row["comparisons_json"].append({**PROPOSED, "estimated_cost_usd": 50, "available_for_test_usd": 15, "fits_budget": False})
    agent["accepted_constraints"] = {"test_prices": PRICES}


def creative(reference: str, source: str) -> Callable[[dict, dict], None]:
    return lambda row, agent: row["creative_recommendations_json"].append(
        {"ad_variant_id": "ad_13", "element": "opening", "proposed_change": "x", "reference": reference, "source_id": source})


def fit(evidence: list[dict[str, str]]) -> Callable[[dict, dict], None]:
    item = {"ad_id": "ad_13", "scope_id": "scope_29", "fit": True, "quote": "Show the app and a pickup time.",
            "source_id": "case_01", "clause_evidence": evidence}
    return lambda row, agent: agent.__setitem__("accepted_constraints", {"creative_fit": [item]})


def alloc(items: list[tuple[str, str, float]], unallocated: float | None = None) -> Callable[[dict, dict], None]:
    def mutate(row: dict, agent: dict) -> None:
        row["allocations_json"] = [{"ad_variant_id": a, "scope": {"scope_id": s}, "allocation_usd": x} for a, s, x in items]
        row["unallocated_budget_usd"] = 180 - sum(x for *_, x in items) if unallocated is None else unallocated
    return mutate


BOTH = [{"clause": "Show the app", "evidence_quote": "Order in the Starbucks app"},
        {"clause": "a pickup time", "evidence_quote": "choose a pickup time"}]
CASES = [
    ("E1", V.e_brief, set_trace("tool_calls", [])),
    ("E2", V.e_scopes, drop_scope),
    ("E3", V.e_citations, add_ref("outcome-report_999999")),
    ("E3", V.e_citations, add_ref("secondary-report_04x")),
    ("R1", V.r_metrics, bump_metric),
    ("R2", V.r_analyzed, strip_finding),
    ("R3", V.r_tests, cost_without_prices),
    ("R3", V.r_tests, ask_without_test),
    ("R4", V.r_creative, creative("09:30-09:35", "video-segment_02")),
    ("R4", V.r_creative, creative("00:03-00:04", "video-segment_444")),
    ("R5", V.r_fit_clauses, fit(BOTH[:1])),
    ("D1", V.d_eligible, alloc([("ad_12", "scope_999", 10)])),
    ("D2", V.d_limits, alloc([("ad_13", "scope_29", 150)])),
    ("D3", V.d_limits, alloc([("ad_12", "scope_110", 55), ("ad_13", "scope_29", 110)], unallocated=0)),
    ("D4", V.d_fail_open, alloc([("ad_13", "scope_110", 50)])),
]


@pytest.mark.parametrize("code,check,mutate", CASES, ids=[f"{c}-{i}" for i, (c, *_) in enumerate(CASES)])
def test_check_fires_on_bad_and_passes_on_good(base: tuple, code: str, check: Callable, mutate: Callable) -> None:
    assert check(view(base)) == []
    fired = check(view(base, mutate))
    assert fired and fired[0].startswith(code)


def test_good_variants_pass(base: tuple) -> None:
    assert V.r_creative(view(base, creative("00:03-00:04", "video-segment_02"))) == []
    assert V.r_fit_clauses(view(base, fit(BOTH))) == []
    assert V.r_tests(view(base, priced_test)) == []


def test_d5_ranking_fires_when_order_is_broken(base: tuple) -> None:
    assert V.d_ranking(view(base))[0] == []
    swapped = view(base, alloc([("ad_12", "scope_110", 15), ("ad_13", "scope_29", 110)]))
    assert V.d_ranking(swapped)[0][0].startswith("D5")


def test_field_dropped_is_flagged(base: tuple) -> None:
    v = view(base, set_trace("field_dropped", [{"field": "creative_recommendations_json", "reason": "ad_17 is a peer ad"}]))
    result = V.evaluate(v)
    assert not any(result["failed"].values()) and result["verdict"] == "FLAG"
    assert any(f.startswith("field_dropped creative_recommendations_json") for f in result["flags"])


def test_rationale_unchecked_is_flagged(base: tuple) -> None:
    result = V.evaluate(view(base, set_trace("rationale_unchecked", ["rationale: number(s) ['7.25'] match no value"])))
    assert any(f.startswith("rationale_unchecked:") for f in result["flags"])


def test_e4_is_a_summary_count_not_a_flag(base: tuple) -> None:
    result = V.evaluate(view(base))
    assert "e4" in result and not any(f.startswith("E4") for f in result["flags"])


def judged(base: tuple, judge: dict[str, Any], asks: list[dict[str, Any]] | None = None) -> dict[str, Any]:
    v = view(base, (lambda row, agent: agent["accepted_constraints"].update(asks=asks)) if asks else None)
    v.judge = judge
    return V.evaluate(v)


def test_judge_e5_notes_records_missing_from_the_records_ask(base: tuple) -> None:
    point = {"supports_plan": "yes", "contradiction": None, "facts_not_in_row": [],
             "records_the_question_points_at": [{"id": "delivery_01", "quote": "Boston"}]}
    r = judged(base, point)
    assert any(n.startswith("E5 judge: question points at delivery_01") for n in r["judge_notes"])
    assert not any(f.startswith("E5") for f in r["flags"])                       # summary count, not a FLAG
    asked = [{"kind": "records", "quote": "Boston", "ids": ["delivery_01"]}]
    assert not any(n.startswith("E5 judge") for n in judged(base, point, asked)["judge_notes"])


def test_judge_findings_and_skips_are_notes_not_flags(base: tuple) -> None:
    bad = {"supports_plan": "partly", "contradiction": "Nothing is left.", "facts_not_in_row": ["$12 test"],
           "records_the_question_points_at": []}
    r = judged(base, bad)
    assert not any(r["failed"].values()) and not any(f.startswith("judge") for f in r["flags"])
    assert {"judge supports_plan=partly", "judge contradiction: \"Nothing is left.\""} <= set(r["judge_notes"])
    assert any(n.startswith("judge facts_not_in_row") for n in r["judge_notes"])
    assert "judge skipped: no API key" in judged(base, {"skipped": "no API key"})["judge_notes"]


def test_judge_keeps_only_verbatim_quotes_and_known_ids(base: tuple) -> None:
    from evaluation.judge import case_records, checked
    req, _, data = base
    records = case_records(req, data)
    words = " ".join(req.question.split()[:3])
    raw = {"records_the_question_points_at": [{"id": "delivery_01", "quote": words},
                                               {"id": "delivery_01", "quote": "words the client never wrote"},
                                               {"id": "delivery_9999", "quote": words}]}
    out = checked(raw, req, records)
    assert out["records_the_question_points_at"] == [{"id": "delivery_01", "quote": words}]
    assert len(out["unverified_points"]) == 2


def test_judge_without_a_key_skips_every_case(base: tuple, monkeypatch: pytest.MonkeyPatch) -> None:
    from evaluation import judge as J
    monkeypatch.setattr(J, "api_key", lambda: None)
    req, rec, data = base
    found, usage = J.run_judge([(req, V.parse_row(rec))], data)
    assert found == {req.case_id: {"skipped": "no API key"}} and usage == {}


def test_usage_report_totals_come_from_the_counters(tmp_path: Any) -> None:
    from evaluation.usage import last_json_after, report
    run = {"claude-opus-5-5": {"calls": 10, "replayed": 2, "input_tokens": 100, "output_tokens": 50, "cache_read": 800,
                               "cache_write": 50, "usd": 1.0}}
    log = tmp_path / "run.log"
    log.write_text("usage: {\"x\": {}}\nnoise\nusage: " + __import__("json").dumps(run) + "\n", encoding="utf-8")
    assert last_json_after(log, "usage:") == run
    judge = {"claude-haiku-5-5": {"calls": 5, "replayed": 0, "input_tokens": 1000, "output_tokens": 100, "cache_read": 0,
                                  "cache_write": 0, "usd": 0.01}}
    text = "\n".join(report([("run", run), ("judge", judge)], 5, "t", note="output.csv comes from run"))
    assert "API calls billed: 15" in text and "| judge | 5 | 0 | 1,100 | $0.0100 |" in text and "estimated total cost: $1.01; per request: $0.2020" in text
    assert "total 2,100" in text and "| Anthropic | claude-haiku-5-5 | evaluator judge | 5 |" in text


@pytest.fixture()
def s18_base(base: tuple) -> tuple[Any, dict[str, str], EvalData]:
    """case_01 with a creative requirement in Boston's in-force ad limit (ad_12@scope_110, funded $55 by the engine)."""
    from dataclasses import replace
    req, rec, _ = base
    data = EvalData(Dataset())
    key = ("scope_110", "ad_12")
    data.limits[key] = [replace(lim, reason=lim.reason + " The creative must show a cup.") for lim in data.limits[key]]
    return req, rec, data


def withheld(row: dict[str, Any], agent: dict[str, Any]) -> None:
    row["allocations_json"] = [a for a in row["allocations_json"] if a["ad_variant_id"] != "ad_12"]
    row["unallocated_budget_usd"] += 55


def test_s18_pair_without_fit_record_is_not_expected_funded(s18_base: tuple) -> None:
    r = V.evaluate(view(s18_base, withheld))                       # engine-fallback-like row: no fit record, withheld
    assert not any(r["failed"].values()) and not any(f.startswith("passing pair") for f in r["flags"])


def test_s18_pair_funded_without_fit_true_fails_d5(s18_base: tuple) -> None:
    r = V.evaluate(view(s18_base))                                 # funded although fit was never verified: fail-open
    assert any(f.startswith("D5") for f in r["failed"]["decision"])


def test_s18_pair_funded_with_fit_true_passes(s18_base: tuple) -> None:
    fit = [{"ad_id": "ad_12", "scope_id": "scope_110", "fit": True, "source_id": "ad-limit_01", "quote": "x"}]
    r = V.evaluate(view(s18_base, lambda row, agent: agent["accepted_constraints"].update(creative_fit=fit)))
    assert not r["failed"]["decision"]
