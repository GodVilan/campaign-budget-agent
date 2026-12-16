"""Sample scorer: compare a predictions CSV for the 37 sample cases against dataset/sample_output.csv.

Usage: python code/evaluation/main.py --samples PREDICTIONS_CSV
Prints the metrics table and writes code/evaluation/sample_metrics.md and scratch/sample_diffs.csv.
Headline = row-exact (SPEC_CARD §10 D1); plan-exact is the G2 floor.
"""
from __future__ import annotations

import argparse
import json
import csv
import sys
from collections import Counter
from pathlib import Path

CODE_DIR = Path(__file__).resolve().parents[1]
if str(CODE_DIR) not in sys.path:
    sys.path.insert(0, str(CODE_DIR))

from evaluation.scorer import METRIC_ATTRS, CaseScore, aggregate, build_facts, prf, score_case  # noqa: E402
from loaders import DATASET_DIR, REPO_ROOT, Dataset, load_requests  # noqa: E402
from writer import read_output  # noqa: E402

METRICS_MD = CODE_DIR / "evaluation" / "sample_metrics.md"
DIFFS_CSV = REPO_ROOT / "scratch" / "sample_diffs.csv"


def by_case(path: Path) -> dict[str, dict[str, str]]:
    """First record per case_id; later duplicates are ignored (the validator reports them)."""
    out: dict[str, dict[str, str]] = {}
    for rec in read_output(path)[1]:
        out.setdefault(rec.get("case_id", ""), rec)
    return out


def score_all(predictions: Path, gold_path: Path, requests_path: Path) -> list[CaseScore]:
    requests = load_requests(requests_path)
    gold, ours = by_case(gold_path), by_case(predictions)
    ds = Dataset(DATASET_DIR)
    facts = build_facts(ds, ds.requests + ds.sample_requests)
    return [score_case(r, gold[r.case_id], ours.get(r.case_id), facts) for r in requests]


def table_lines(scores: list[CaseScore]) -> list[str]:
    flags, counts = aggregate(scores)
    lines = [f"| {'metric':34} | {'pass':>5} | {'total':>5} | {'pct':>6} |", f"|{'-' * 36}|{'-' * 7}|{'-' * 7}|{'-' * 8}|"]
    for name, ok, total in flags:
        lines.append(f"| {name:34} | {ok:>5} | {total:>5} | {100 * ok / max(total, 1):>5.1f}% |")
    for path in METRIC_ATTRS:
        ok, total = counts[f"rows.{path}.match"], counts[f"rows.{path}.total"]
        lines.append(f"| {'row ' + path:34} | {ok:>5} | {total:>5} | {100 * ok / max(total, 1):>5.1f}% |")
    lines += count_lines(counts)
    return lines


def count_lines(counts: Counter) -> list[str]:
    p, r, f1 = prf(counts)
    return [
        f"| {'evidence precision':34} | {p:>13.3f} | {'':6} |",
        f"| {'evidence recall':34} | {r:>13.3f} | {'':6} |",
        f"| {'evidence F1':34} | {f1:>13.3f} | {'':6} |",
        f"| {'unsupported source_ids (count)':34} | {counts['evidence.unsupported']:>13} | {'':6} |",
        f"| {'fail-open allocations (count)':34} | {counts['fail_open.allocations']:>13} | {'':6} |",
        f"| {'cap/limit/budget breaches (count)':34} | {counts['breaches']:>13} | {'':6} |",
    ]


def write_reports(scores: list[CaseScore], lines: list[str], predictions: Path) -> None:
    flags = {n: ok for n, ok, _ in aggregate(scores)[0]}
    failing = [s.case_id for s in scores if not s.flags.get("row_exact")]
    md = [
        "# Sample metrics", "",
        f"- predictions: `{predictions}`", "- gold: `dataset/sample_output.csv`",
        f"- headline row-exact: **{flags['row_exact']}/{len(scores)}**; plan-exact (G2 floor): **{flags['plan_exact']}/{len(scores)}**",
        "", *lines, "", f"Cases not row-exact ({len(failing)}): {', '.join(failing) or 'none'}", "",
    ]
    METRICS_MD.write_text("\n".join(md), encoding="utf-8")
    DIFFS_CSV.parent.mkdir(parents=True, exist_ok=True)
    with open(DIFFS_CSV, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["case_id", "field", "gold", "ours"])
        for s in scores:
            w.writerows([s.case_id, fld, g, o] for fld, g, o in s.diffs)


def verdicts_main(args: argparse.Namespace) -> int:
    """--verdicts: independent per-case verdicts from an output.csv and its traces -> evaluation.md."""
    from evaluation.report import gold_agreement, run_verdicts, write_md
    requests = args.requests or DATASET_DIR / "marketing_requests.csv"
    results, usage = run_verdicts(args.output, args.traces, requests, judge=not args.no_judge)
    agreement = gold_agreement(results, args.output, args.gold, requests) if args.gold_agreement else None
    write_md(args.out, args.output, args.traces, args.run_id, results, agreement)
    counts = {k: sum(r["verdict"] == k for r in results) for k in ("PASS", "FLAG", "FAIL")}
    print(f"verdicts: {counts} -> {args.out}")
    print(f"judge usage: {json.dumps(usage) if usage else 'not run'}")
    if agreement:
        print("\n".join(agreement))
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Score sample predictions against gold, or write per-case verdicts.")
    ap.add_argument("--samples", type=Path, help="predictions CSV for the sample cases (gold scorer)")
    ap.add_argument("--gold", type=Path, default=DATASET_DIR / "sample_output.csv")
    ap.add_argument("--requests", type=Path, default=None)
    ap.add_argument("--verdicts", action="store_true", help="write evaluation.md with one verdict per case")
    ap.add_argument("--output", type=Path, default=REPO_ROOT / "output.csv", help="output CSV to judge (--verdicts)")
    ap.add_argument("--traces", type=Path, default=CODE_DIR / "traces", help="trace dir (--verdicts)")
    ap.add_argument("--out", type=Path, default=CODE_DIR / "evaluation" / "evaluation.md")
    ap.add_argument("--run-id", default="unnamed")
    ap.add_argument("--no-judge", action="store_true", help="skip the independent LLM judge (--verdicts)")
    ap.add_argument("--gold-agreement", action="store_true", help="also compare FAILs with gold-scorer misses (samples)")
    args = ap.parse_args(argv)
    if args.verdicts:
        return verdicts_main(args)
    if args.samples is None:
        ap.error("--samples is required unless --verdicts is given")
    args.requests = args.requests or DATASET_DIR / "sample_marketing_requests.csv"
    scores = score_all(args.samples, args.gold, args.requests)
    lines = table_lines(scores)
    print("\n".join(lines))
    write_reports(scores, lines, args.samples)
    print(f"wrote {METRICS_MD.relative_to(REPO_ROOT)} and {DIFFS_CSV.relative_to(REPO_ROOT)} "
          f"({sum(len(s.diffs) for s in scores)} diff rows)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
