"""Guardrails (offline; the model is a scripted stub): fail-closed statuses, malformed model output, missing key,
caps, and input dependence. Already covered elsewhere and not repeated here: pending secondary
(test_engine_rules::test_s5_pending..., test_s12_null_cap_with_pending_secondary_funds_nothing), unverified creative
requirement (test_s18_creative_requirement_blocks_and_flags, test_agent_gate::test_fit_false_withholds_an_unflagged_pair,
test_fit_true_missing_a_clause_observation_becomes_fit_false), keyless single case
(test_agent_gate::test_keyless_run_falls_back_to_engine_plan)."""
from __future__ import annotations

import json
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Callable

import pytest
from engine_fixtures import FakeDataset, ad, req, scope

import agent.llm as llm_mod
import main
from agent.llm import LLM
from agent.loop import MAX_REPAIRS, MAX_STEPS, run_agent_case
from agent.rules import check_asks
from agent.tools import CaseTools
from engine.case import DataIndex
from engine.constraints import Constraints
from engine.run import run_case

QUESTION = "Book the best placement within the limit."


def two_pairs() -> FakeDataset:
    ds = FakeDataset(case_scopes=[scope("scope_1", cap=None)], ads=[ad("ad_1"), ad("ad_2")])
    ds.pair(1, "scope_1", "ad_1", spend=50, outcomes=10)          # $5/order, 5% rate: funded
    ds.pair(2, "scope_1", "ad_2", spend=50, outcomes=5)           # $10/order, 5% rate: second choice
    return ds


def funded(row: Any) -> dict[str, float]:
    return {a.ad_variant_id: a.allocation_usd for a in row.allocations_json}


# ---------------- fail-closed ----------------

def test_partial_window_never_funds() -> None:
    for rep in ("secondary-report_1", "outcome-report_1"):
        ds = two_pairs()
        row = run_case(ds.case(), Constraints(measurement_class={rep: "incomplete"})).row
        m = next(m for m in row.decision_metrics_json if m.ad_variant_id == "ad_1")
        assert "partial_window" in (m.primary.status, m.secondary.status) and "ad_1" not in funded(row)


def test_unavailable_never_funds() -> None:
    ds = two_pairs()
    ds.secondary_reports = [replace(r, denominator=0, numerator=0) if r.delivery_id == "delivery_1" else r
                            for r in ds.secondary_reports]
    row = run_case(ds.case()).row
    assert "ad_1" not in funded(row) and "ad_2" in funded(row)
    ds2 = two_pairs()
    ds2.outcome_reports = [r for r in ds2.outcome_reports if r.delivery_id != "delivery_1"]
    assert "ad_1" not in funded(run_case(ds2.case()).row)


def test_pending_never_funds_in_a_capped_scope() -> None:
    ds = FakeDataset(case_scopes=[scope("scope_1", cap=80.0)], ads=[ad("ad_1")])
    ds.pair(1, "scope_1", "ad_1", num=None, sec_settles="2026-06-30")
    row = run_case(ds.case()).row
    assert funded(row) == {} and row.unallocated_budget_usd == 100.0


# ---------------- scripted model ----------------

class ScriptedLLM:
    """Stands in for LLM in the loop: each call returns the tool_use blocks the script gives for that call number."""
    model, breaker = "claude-opus-5-5", None

    def __init__(self, script: Callable[[int], list[tuple[str, Any]]], output_tokens: int = 10) -> None:
        self.script, self.calls, self.output_tokens = script, 0, output_tokens

    def request(self, system: str, tools: list[dict[str, Any]], messages: list[dict[str, Any]], **kw: Any) -> dict[str, Any]:
        self.calls += 1
        blocks = [{"type": "tool_use", "id": f"tu_{self.calls}_{i}", "name": n, "input": inp}
                  for i, (n, inp) in enumerate(self.script(self.calls))]
        return {"content": blocks, "stop_reason": "tool_use", "model": self.model,
                "usage": {"input_tokens": 10, "output_tokens": self.output_tokens}}


def agent_run(script: Callable[[int], list[tuple[str, Any]]], **kw: Any) -> tuple[Any, dict[str, Any], Any]:
    ds = two_pairs()
    case = ds.case(req(question=QUESTION))
    llm = ScriptedLLM(script, **kw)
    row, trace = run_agent_case(case, DataIndex(ds), llm)  # type: ignore[arg-type]
    return row, trace, run_case(case).row


@pytest.mark.parametrize("bad", ["{not json", {"asks": [], "constraints": {}, "rationale": "Fund ad_1.",
                                                "comparisons": [{"status": "maybe", "arms": [], "varied": [], "held_fixed": []}]}])
def test_malformed_output_is_repaired_then_falls_back_to_the_engine(bad: Any) -> None:
    row, trace, engine = agent_run(lambda n: [("submit_plan", bad)])
    assert trace["repairs"] == MAX_REPAIRS and trace["fallback_reason"] == "repairs_exhausted"
    assert all(any(d.startswith("schema") for d in p["diffs"]) for p in trace["proposals"])
    assert row == engine and not trace["accepted"]


def test_step_cap_stops_the_loop_and_falls_back() -> None:
    row, trace, engine = agent_run(lambda n: [("get_case", {})])
    assert trace["steps"] == MAX_STEPS and trace["fallback_reason"] == "step_cap" and row == engine


def test_case_usd_cap_stops_after_the_expensive_call() -> None:
    row, trace, engine = agent_run(lambda n: [("get_case", {})], output_tokens=100_000)   # $2.00 per call on Opus
    assert trace["fallback_reason"] == "cap:usd" and trace["steps"] == 1 and row == engine


def test_run_usd_cap_stops_before_any_call(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setattr(llm_mod, "CACHE_DIR", tmp_path / "llm")
    calls: list[Any] = []
    llm = LLM("test-key", budget_usd=0.0)
    fake = SimpleNamespace(create=lambda **kw: calls.append(kw))
    llm.client = SimpleNamespace(messages=fake, beta=SimpleNamespace(messages=fake))  # type: ignore[assignment]
    ds = two_pairs()
    row, trace = run_agent_case(ds.case(req(question=QUESTION)), DataIndex(ds), llm)
    assert trace["fallback_kind"] == "budget" and calls == [] and row == run_case(ds.case(req(question=QUESTION))).row


# ---------------- missing key: the whole run completes on the engine plan ----------------

def test_keyless_run_completes_with_engine_rows_flagged_no_key(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setattr(main, "api_key", lambda: None)
    monkeypatch.setattr(main, "TRACE_DIR", tmp_path / "traces")
    args = ["--cases", "samples", "--limit", "3", "--workers", "1"]
    assert main.main(args + ["--out", str(tmp_path / "agent.csv")]) == 0
    traces = [json.loads(p.read_text())["agent"] for p in sorted((tmp_path / "traces").glob("case_*.json"))]
    assert len(traces) == 3 and all(t["fallback_kind"] == "no_key" for t in traces)
    assert main.main(args + ["--no-agent", "--out", str(tmp_path / "engine.csv")]) == 0
    assert (tmp_path / "agent.csv").read_bytes() == (tmp_path / "engine.csv").read_bytes()


# ---------------- input dependence ----------------

def test_blank_deliveries_fund_nothing() -> None:
    ds = two_pairs()
    ds.deliveries = []
    row = run_case(ds.case()).row
    assert funded(row) == {} and row.unallocated_budget_usd == 100.0


def test_swapped_outcomes_swap_the_plan() -> None:
    ds = two_pairs()
    before = funded(run_case(ds.case()).row)
    counts = {r.delivery_id: r.count for r in ds.outcome_reports}
    ds.outcome_reports = [replace(r, count=counts["delivery_2" if r.delivery_id == "delivery_1" else "delivery_1"])
                          for r in ds.outcome_reports]
    after = funded(run_case(ds.case()).row)
    assert set(before) == {"ad_1"} and set(after) == {"ad_2"}


def test_changed_budget_and_cutoff_change_the_plan() -> None:
    ds = two_pairs()
    base = run_case(ds.case()).row
    assert run_case(ds.case(req(budget_usd=40.0))).row.allocations_json != base.allocations_json
    early = run_case(ds.case(req(as_of="2026-05-01"))).row           # before every delivery and report
    assert funded(early) == {} and funded(base) != {}


def test_blank_or_swapped_question_rejects_asks_quoting_the_old_one() -> None:
    ds = two_pairs()
    ask = [{"kind": "test", "quote": "Book the best placement"}]
    for question in ("", "Report the cheapest audience only."):
        tools = CaseTools(ds.case(req(question=question)), DataIndex(ds), None)
        diffs, accepted = check_asks(tools, ask, run_case(tools.case).row)
        assert accepted == [] and diffs[0].startswith("ask_rejected")
