"""Entry point: load -> engine -> writer -> validator, with one trace file per case.

Usage:
  python code/main.py --cases scored --out output.csv            # agent + gate (needs ANTHROPIC_API_KEY or .env)
  python code/main.py --no-agent --cases samples --out runs/v0/samples_output.csv   # engine only
Without a key the agent path degrades to the engine plan per case (fallback_reason no_api_key).
Output gate (agent mode): if the API account fails (circuit breaker) or more than API_FALLBACK_MAX_SHARE of cases
fall back for API reasons, the run exits non-zero and the output file is left untouched.
"""
from __future__ import annotations

import argparse
import json
import sys
import threading
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from agent.llm import LLM, api_key
from config import API_FALLBACK_MAX_SHARE, MAX_RUN_USD
from agent.loop import run_agent_case
from engine.case import DataIndex
from engine.run import CaseResult, run_case
from loaders import CODE_DIR, DATASET_DIR, REPO_ROOT, Dataset, Request
from validator import report, validate_against
from writer import write_output

TRACE_DIR = CODE_DIR / "traces"
OPTIONS: dict[str, object] = {}


def parse_args(argv: list[str] | None) -> argparse.Namespace:
    ap = argparse.ArgumentParser(description="Generate campaign plans.")
    ap.add_argument("--no-agent", action="store_true", help="deterministic engine only")
    ap.add_argument("--workers", type=int, default=6, help="parallel cases in agent mode")
    ap.add_argument("--max-usd", type=float, default=MAX_RUN_USD, help="run-level API spend cap (agent mode)")
    ap.add_argument("--trace-dir", type=Path, default=None, help="where per-case traces go (default code/traces)")
    ap.add_argument("--case-ids", default=None, help="comma-separated case ids (subset runs)")
    ap.add_argument("--cases", choices=["samples", "scored"], default="scored")
    ap.add_argument("--limit", type=int, default=None, help="only the first N requests (smoke runs)")
    ap.add_argument("--out", type=Path, default=None, help="output CSV (default: repo-root output.csv for scored)")
    return ap.parse_args(argv)


def select_requests(ds: Dataset, cases: str, limit: int | None, case_ids: str | None = None) -> list[Request]:
    reqs = ds.sample_requests if cases == "samples" else ds.requests
    if case_ids:
        wanted = set(case_ids.split(","))
        reqs = [r for r in reqs if r.case_id in wanted]
    return reqs[:limit] if limit else reqs


def write_trace(result: CaseResult) -> None:
    trace_dir = Path(OPTIONS.get("trace_dir") or TRACE_DIR)
    trace_dir.mkdir(parents=True, exist_ok=True)
    path = trace_dir / f"{result.row.case_id}.json"
    path.write_text(json.dumps(result.trace, indent=1, ensure_ascii=False, default=str) + "\n", encoding="utf-8")


def run(requests: list[Request], index: DataIndex) -> list[CaseResult]:
    results = []
    for req in requests:
        result = run_case(index.case(req))
        write_trace(result)
        results.append(result)
    return results


PROGRESS = {"done": 0, "lock": threading.Lock()}


def run_one_agent(req: Request, index: DataIndex, llm: LLM | None, total: int = 0) -> CaseResult:
    case = index.case(req)
    engine = run_case(case)
    row, agent_trace = run_agent_case(case, index, llm)
    result = CaseResult(row, {**engine.trace, "agent": agent_trace}, engine.decision, engine.limits)
    write_trace(result)
    with PROGRESS["lock"]:  # type: ignore[union-attr]
        PROGRESS["done"] += 1  # type: ignore[operator]
        spent = llm.total_usd() if llm else 0.0
        print(f"[{PROGRESS['done']}/{total}] {req.case_id} accepted={agent_trace.get('accepted')} "
              f"fallback={agent_trace.get('fallback_reason')} case_usd={agent_trace.get('usd')} run_usd={spent:.2f}", flush=True)
    return result


def run_agent(requests: list[Request], index: DataIndex, workers: int,
              max_usd: float) -> tuple[list[CaseResult], LLM | None]:
    key = api_key()
    llm = make_llm(key, max_usd) if key else None
    print(f"agent mode: key_present={bool(key)} workers={workers} max_usd={max_usd:g}", flush=True)
    with ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
        results = list(pool.map(lambda r: run_one_agent(r, index, llm, len(requests)), requests))
    return results, llm


def make_llm(key: str, max_usd: float) -> LLM:
    return LLM(key, budget_usd=max_usd)


def output_gate(results: list[CaseResult], llm: LLM | None) -> str | None:
    """Why the output must not be written (None = write). Account failure, or API-reason fallbacks > the share."""
    if llm is not None and llm.breaker:
        return f"circuit breaker open: {llm.breaker}"
    kinds = [((r.trace.get("agent") or {}).get("fallback_kind")) for r in results]
    api = sum(1 for k in kinds if k in ("account", "api"))
    if results and api / len(results) > API_FALLBACK_MAX_SHARE:
        return f"{api}/{len(results)} cases fell back for API reasons (> {API_FALLBACK_MAX_SHARE:.0%})"
    return None


def summarize(results: list[CaseResult]) -> None:
    kinds = Counter(v["kind"] for r in results for v in r.trace["verifier"])
    flags = Counter(f for r in results for fl in r.trace["flags"].values() for f in fl)
    print(f"cases={len(results)} allocated=${sum(sum(a.allocation_usd for a in r.row.allocations_json) for r in results):,.2f} "
          f"verifier_violations={sum(kinds.values())} {dict(kinds)} flags={dict(flags)}")


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    out = args.out or (REPO_ROOT / "output.csv" if args.cases == "scored" else REPO_ROOT / "runs" / "latest" / "samples_output.csv")
    ds = Dataset(DATASET_DIR)
    requests = select_requests(ds, args.cases, args.limit, args.case_ids)
    index = DataIndex(ds)
    OPTIONS["trace_dir"] = args.trace_dir
    llm = None
    if args.no_agent:
        results = run(requests, index)
    else:
        results, llm = run_agent(requests, index, args.workers, args.max_usd)
        blocked = output_gate(results, llm)
        if blocked:
            print(f"NOT WRITING {out}: {blocked}", file=sys.stderr)
            if llm is not None:
                print("usage:", json.dumps(llm.totals()))
            return 3
    write_output([r.row for r in results], out)
    if llm is not None:
        print("usage:", json.dumps(llm.totals()))
    print(f"wrote {len(results)} rows -> {out}; traces -> {OPTIONS.get('trace_dir') or TRACE_DIR}")
    summarize(results)
    issues = validate_against(out, requests)
    report(issues)
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
