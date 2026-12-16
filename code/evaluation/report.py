"""Write evaluation.md from the per-case verdicts (generated only; every number comes from the verdicts)."""
from __future__ import annotations

import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
from typing import Any

from evaluation.judge import run_judge
from evaluation.recompute import EvalData
from evaluation.verdicts import build_view, evaluate
from loaders import DATASET_DIR, Dataset, load_requests

# Evaluator check groups -> the gold-scorer flags of the same field (sample agreement).
GOLD_FIELDS = {"evidence": ("E",), "metrics": ("R1",), "comparisons": ("R2", "R3"), "creative": ("R4", "R5"),
               "plan": ("D",)}
GOLD_FLAG = {"evidence": ("evidence_ok",), "metrics": ("metric_values", "metric_row_set"),
             "comparisons": ("comparison_keys",), "creative": ("creative_keys",), "plan": ("allocations", "unallocated")}


def run_verdicts(output_csv: Path, traces: Path, requests_path: Path, judge: bool = True
                 ) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Verdict per case in request order (subsets allowed), and the judge's usage (empty when not run)."""
    data = EvalData(Dataset(DATASET_DIR))
    with open(output_csv, encoding="utf-8", newline="") as f:
        rows = {r["case_id"]: r for r in csv.DictReader(f)}
    reqs = [r for r in load_requests(requests_path) if r.case_id in rows]
    views = []
    for req in reqs:
        tpath = traces / f"{req.case_id}.json"
        trace = json.loads(tpath.read_text(encoding="utf-8")) if tpath.exists() else {}
        views.append(build_view(req, rows[req.case_id], trace, data))
    usage: dict[str, Any] = {}
    if judge:
        found, usage = run_judge([(v.req, v.row) for v in views], data)
        for v in views:
            v.judge = found[v.req.case_id]
    return [evaluate(v) for v in views], usage


def failed_codes(r: dict[str, Any]) -> list[str]:
    return [f.split()[0] for fs in r["failed"].values() for f in fs]


def header(output_csv: Path, traces: Path, run_id: str, results: list[dict[str, Any]]) -> list[str]:
    tr = [json.loads(p.read_text(encoding="utf-8")).get("agent") or {} for p in traces.glob("case_*.json")]
    versions = sorted({t.get("prompt_version") for t in tr if t.get("prompt_version")})
    models = sorted({t.get("model") for t in tr if t.get("model")})
    sha = hashlib.sha256(output_csv.read_bytes()).hexdigest()
    counts = Counter(r["verdict"] for r in results)
    return [f"# Evaluation · {run_id}", "", f"- run id: `{run_id}`", f"- PROMPT_VERSION: {', '.join(versions) or 'n/a'}",
            f"- model: {', '.join(models) or 'n/a'}", f"- output: `{output_csv}` sha256 `{sha}`", f"- traces: `{traces}`",
            f"- cases: {len(results)}; PASS {counts['PASS']}, FLAG {counts['FLAG']}, FAIL {counts['FAIL']}", ""]


def summary(results: list[dict[str, Any]]) -> list[str]:
    counts = Counter(r["verdict"] for r in results)
    fails = Counter(c for r in results for c in failed_codes(r))
    flag_types = Counter(f.split(":")[0].split(" ")[0] if not f.startswith("engine") else f.split(":")[0]
                         for r in results for f in r["flags"])
    lines = ["## Summary", "", "| verdict | cases |", "|---|---|"] + [f"| {k} | {counts[k]} |" for k in ("PASS", "FLAG", "FAIL")]
    lines += ["", "| top failure reasons (check) | cases |", "|---|---|"] + [f"| {k} | {n} |" for k, n in fails.most_common(8)]
    lines += ["", "| flag type | count |", "|---|---|"] + [f"| {k} | {n} |" for k, n in flag_types.most_common()]
    lines += ["", f"E4 (data heuristic, summary only): {sum(bool(r.get('e4')) for r in results)} cases with a possible "
              "singled-out record not cited.", ""]
    return lines + judge_summary(results)


def judge_summary(results: list[dict[str, Any]]) -> list[str]:
    js = [r.get("judge") for r in results if r.get("judge") is not None]
    if not js:
        return ["Judge: not run.", ""]
    ok = [j for j in js if "supports_plan" in j]
    sp = Counter(j["supports_plan"] for j in ok)
    e5 = sum(n.startswith("E5 judge") for r in results for n in r.get("judge_notes") or [])
    return ["## Judge (independent model)", "", f"- model {ok[0]['model'] if ok else 'n/a'}, version {js[0].get('version')}; "
            f"judged {len(ok)}, skipped {sum('skipped' in j for j in js)}, errors {sum('error' in j for j in js)}",
            f"- supports_plan: yes {sp['yes']}, partly {sp['partly']}, no {sp['no']}",
            f"- contradictions: {sum(bool(j.get('contradiction')) for j in ok)}; cases with facts_not_in_row: "
            f"{sum(bool(j.get('facts_not_in_row')) for j in ok)}",
            f"- records the question points at: {sum(len(j['records_the_question_points_at']) for j in ok)} verified, "
            f"{sum(len(j.get('unverified_points') or []) for j in ok)} dropped (quote or id not verifiable); E5 judge notes "
            f"(pointed-at record missing from the records ask): {e5}", "- judge findings are summary counts, never per-case FLAGs.", ""]


def entries(results: list[dict[str, Any]]) -> list[str]:
    out = ["## Cases (request order)", ""]
    for r in results:
        out.append(f"### {r['case_id']} · {r['verdict']}")
        out.append(f"- reason: {r['reason']}")
        fails = [f for fs in r["failed"].values() for f in fs]
        out += [f"- failed: {f}" for f in fails] + [f"- flag: {f}" for f in r["flags"]]
        out += [f"- judge (summary only): {n}" for n in r.get("judge_notes") or []]
        out += [f"- trace steps: {r['steps']}", ""]
    return out


def number_check_pass_rate(output_csv: Path, cases: int = 50, draws: int = 200) -> float:
    """Share of random integers 0-300 the rationale number check would accept, over the first `cases` rows (seeded)."""
    import random
    from agent.rules import cited_values, row_values, supported, value_index
    from agent.tools import CaseTools
    from engine.case import DataIndex
    from schema import OutputRow
    ds = Dataset(DATASET_DIR)
    index, reqs, rng, hits, total = DataIndex(ds), {r.case_id: r for r in ds.requests + ds.sample_requests}, random.Random(0), 0, 0
    with open(output_csv, encoding="utf-8", newline="") as f:
        recs = list(csv.DictReader(f))[:cases]
    for rec in recs:
        row = OutputRow.model_validate({k: json.loads(v) if k.endswith("_json") else v for k, v in rec.items()})
        tools = CaseTools(index.case(reqs[row.case_id]), index, None)
        idx = value_index(row_values(tools, row) + cited_values(tools, {r.source_id for r in row.evidence_refs_json}))
        hits += sum(supported(float(rng.randint(0, 300)), idx) for _ in range(draws))
        total += draws
    return hits / total if total else 0.0


def known_limits(output_csv: Path, results: list[dict[str, Any]]) -> list[str]:
    """Limitations stated with numbers computed from this run (generated, never typed)."""
    r2 = [r["case_id"] for r in results if any(c.startswith("R2") for c in failed_codes(r))]
    fit = [x for r in results for x in (r.get("released") or {}).get("s18_fit_true", [])]
    s12 = [x for r in results for x in (r.get("released") or {}).get("s12_null_cap", [])]
    return ["## Known limitations (generated from this run)", "",
            f"- Untested by gold: S18 creative fit released ${sum(fit):,.0f} over {len(fit)} fit=true pairs; S12 NULL "
            f"caps funded ${sum(s12):,.0f} over {len(s12)} pairs. Both carry per-case flags and have known-answer custom cases (evaluation/custom_cases/, s12_null_cap/).",
            f"- R2 on {len(r2)} case(s) ({', '.join(r2) or 'none'}): a completed test pooled an ineligible-audience "
            "delivery; the agent reports eligible-only rates, this evaluator expects the pooled ones. The spec pools "
            "\"when the evidence supports pooling them\", so this is an open interpretation, not a fixed bug.",
            "- Run-to-run variation: temperature cannot be set on the agent model; single sample runs differ by about "
            "one case. Plans and metric rows are engine-owned and deterministic; citations and wording vary.",
            f"- The rationale number check is weak for whole numbers: a random integer 0-300 passes "
            f"{number_check_pass_rate(output_csv):.0%} of the time on this output (seeded, first 50 rows).", ""]


def write_md(path: Path, output_csv: Path, traces: Path, run_id: str, results: list[dict[str, Any]],
             agreement: list[str] | None = None) -> None:
    lines = header(output_csv, traces, run_id, results) + known_limits(output_csv, results) + summary(results) \
        + (agreement or []) + entries(results)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def gold_agreement(results: list[dict[str, Any]], output_csv: Path, gold: Path, requests: Path) -> list[str]:
    """Per field group: evaluator FAIL vs gold-scorer miss on the same field; every disagreement listed."""
    from evaluation.main import score_all
    scores = {s.case_id: s.flags for s in score_all(output_csv, gold, requests)}
    lines, agree, total = ["## Agreement with the gold scorer (samples)", "", "| field | agree | eval FAIL & gold ok | eval ok & gold miss |",
                           "|---|---|---|---|"], 0, 0
    dis: list[str] = []
    for grp, prefixes in GOLD_FIELDS.items():
        a = fp = fn = 0
        for r in results:
            ev_fail = any(c.startswith(prefixes) for c in failed_codes(r))
            gold_miss = not all(scores[r["case_id"]][f] for f in GOLD_FLAG[grp])
            a += ev_fail == gold_miss
            fp += ev_fail and not gold_miss
            fn += gold_miss and not ev_fail
            if ev_fail != gold_miss:
                dis.append(f"- {r['case_id']} {grp}: evaluator {'FAIL' if ev_fail else 'ok'}, gold {'miss' if gold_miss else 'ok'}")
        agree, total = agree + a, total + len(results)
        lines.append(f"| {grp} | {a}/{len(results)} | {fp} | {fn} |")
    return lines + ["", f"Overall agreement: {agree}/{total}", "", "Disagreements:"] + (dis or ["- none"]) + [""]
