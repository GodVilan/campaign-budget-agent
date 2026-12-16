"""Generate code/README.md from the final run (runs/v4, replaying runs/v3 and runs/v2), the generated reports and the code's own constants.
No number in the README is typed by hand: each placeholder below is filled from one of those sources.

usage: python code/evaluation/readme.py [--run runs/v2] [--samples runs/p3/samples_p39d.csv]
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import tempfile
from collections import Counter
from datetime import datetime
from pathlib import Path
from typing import Any

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))

from agent import loop  # noqa: E402
from config import API_FALLBACK_MAX_SHARE  # noqa: E402
from evaluation.main import score_all  # noqa: E402
from evaluation.report import run_verdicts  # noqa: E402
from evaluation.usage import last_json_after  # noqa: E402
from loaders import DATASET_DIR, REPO_ROOT  # noqa: E402

TEMPLATE = (CODE / "docs" / "README.template.md")


def find(pattern: str, text: str) -> str:
    m = re.search(pattern, text, re.M)
    if m is None:
        raise SystemExit(f"README source missing: {pattern!r}")
    return m.group(1)


def runtime(run: Path) -> str:
    status = (run / "status.txt").read_text(encoding="utf-8")
    t0, t1 = (datetime.strptime(find(rf"^{k} (\S+)", status), "%Y-%m-%dT%H:%M:%SZ") for k in ("start", "end"))
    mins, secs = divmod(int((t1 - t0).total_seconds()), 60)
    return f"{mins} min {secs} s"


def billed(run: Path) -> tuple[float, int]:
    """USD and API calls billed by one run: its agent/media counters plus its judge pass (replays cost $0)."""
    usage = [*last_json_after(run / "run.log", "usage:").values(), *last_json_after(run / "judge.log", "judge usage:").values()]
    return sum(u["usd"] for u in usage), sum(u["calls"] for u in usage)


def run_facts(run: Path, bases: list[Path]) -> dict[str, Any]:
    """The final run (which replays `bases` from the cache) and the cost of all of them, so nothing hides in replay."""
    man = json.loads((run / "manifest.json").read_text(encoding="utf-8"))
    spent = [billed(b) for b in bases]
    cost_r, calls_r = billed(run)
    cost, calls = cost_r + sum(c for c, _ in spent), calls_r + sum(n for _, n in spent)
    agents = [json.loads(p.read_text(encoding="utf-8"))["agent"] for p in (run / "traces").glob("case_*.json")]
    n = len(agents)
    return {"py": man["python"], "commit": man["commit"][:7], "prompt": man["PROMPT_VERSION"], "judge": man["JUDGE_VERSION"],
            "agent_model": man["models"]["agent"], "judge_model": man["models"]["judge"], "max_usd": man["run"]["max_usd"],
            "workers": man["run"]["workers"], "cases": n, "run_name": run.name,
            "base_name": " and ".join(b.name for b in bases), "runtime": runtime(run),
            "runtime_base": ", ".join(f"{b.name} {runtime(b)}" for b in bases), "calls": f"{calls:,}",
            "calls_run": f"{calls_r:,}", "cost": f"{cost:.2f}", "cost_run": f"{cost_r:.2f}", "n_runs": len(bases) + 1,
            "per_req": f"{cost / n:.4f}", "fallbacks": sum(bool(a.get("fallback_reason")) for a in agents)}


def report_facts() -> dict[str, Any]:
    ev = (CODE / "evaluation" / "evaluation.md").read_text(encoding="utf-8")
    sm = (CODE / "evaluation" / "sample_metrics.md").read_text(encoding="utf-8")
    lim = find(r"^- Untested by gold: (.*)$", ev)
    return {"pass": find(r"^\| PASS \| (\d+) \|", ev), "flag": find(r"^\| FLAG \| (\d+) \|", ev),
            "fail": find(r"^\| FAIL \| (\d+) \|", ev), "s18_usd": find(r"released \$([\d,]+)", lim),
            "s18_pairs": find(r"over (\d+) fit=true", lim), "s12_usd": find(r"funded \$([\d,]+)", lim),
            "s12_pairs": find(r"over (\d+) pairs\.", lim), "num_check": find(r"passes (\d+%) of the time", ev),
            "row": find(r"^\| row_exact\s+\|\s+(\d+)", sm), "plan": find(r"^\| plan_exact\s+\|\s+(\d+)", sm),
            "n": find(r"^\| row_exact\s+\|\s+\d+\s+\|\s+(\d+)", sm), "p": find(r"evidence precision\s+\|\s+([\d.]+)", sm),
            "r": find(r"evidence recall\s+\|\s+([\d.]+)", sm)}


def sample_facts(samples: Path) -> dict[str, Any]:
    gold, reqs = DATASET_DIR / "sample_output.csv", DATASET_DIR / "sample_marketing_requests.csv"
    misses = [s.case_id for s in score_all(samples, gold, reqs) if not s.flags["row_exact"]]
    ids = lambda p: {r["case_id"]: {e["source_id"] for e in json.loads(r["evidence_refs_json"])} for r in csv.DictReader(open(p))}
    g, o = ids(gold), ids(samples)
    fp = Counter(i.rsplit("_", 1)[0] for c in o for i in o[c] - g[c])
    with tempfile.TemporaryDirectory() as empty:  # gold rows have no traces; the judge replays from its cache
        judged, _ = run_verdicts(gold, Path(empty), reqs)
    sp = Counter((r.get("judge") or {}).get("supports_plan") for r in judged)
    return {"misses": ", ".join(misses), "n_misses": len(misses), "fp_ads": fp["ad"], "fp_all": sum(fp.values()),
            "gold_partly": sp["partly"], "gold_n": len(judged)}


def code_facts() -> dict[str, Any]:
    return {"steps": loop.MAX_STEPS, "repairs": loop.MAX_REPAIRS, "case_usd": f"{loop.MAX_USD:.2f}",
            "tokens": f"{loop.MAX_TOKENS:,}", "secs": int(loop.MAX_SECONDS), "api_share": f"{API_FALLBACK_MAX_SHARE:.0%}"}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", type=Path, default=REPO_ROOT / "runs" / "v4")
    ap.add_argument("--base", type=Path, action="append", help="a run the final run replays (repeatable; default v2, v3)")
    ap.add_argument("--samples", type=Path, default=REPO_ROOT / "runs" / "p3" / "samples_p39d.csv")
    args = ap.parse_args()
    bases = args.base or [REPO_ROOT / "runs" / "v2", REPO_ROOT / "runs" / "v3"]
    facts = {**run_facts(args.run, bases), **report_facts(), **sample_facts(args.samples), **code_facts()}
    text = TEMPLATE.read_text(encoding="utf-8").format(**facts)
    (CODE / "README.md").write_text(text, encoding="utf-8")
    print(json.dumps(facts, indent=1), f"\nREADME.md: {len(text.encode('utf-8'))} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
