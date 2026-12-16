"""Per-case verdicts: Evidence, Reasoning, Decision checks re-derived from the dataset and the trace.

A check returns a list of failure strings (empty = pass). Flags are informational (S12 NULL-cap funding,
S18 fit decisions, field_dropped, rationale_unchecked, engine fallbacks, unfunded passing pairs). E4 (possible
singled-out records, a data heuristic) and the judge's findings are summary counts only. Verdict: FAIL if any check fails, else FLAG
if any flag, else PASS.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any

from evaluation.recompute import CONF, EvalData, PairMetric, in_force, needs_creative_fit, pair_metric, rank
from loaders import Request

_TR = str.maketrans({"‘": "'", "’": "'", "“": '"', "”": '"', "–": "-", "—": "-",
                     "−": "-", " ": " "})


def norm(text: str) -> str:
    return " ".join(str(text or "").translate(_TR).split())


def numbers(text: str) -> list[float]:
    out = []
    for tok in norm(text).replace("$", " ").replace("/", " ").replace("-", " ").split():
        try:
            out.append(float(tok.strip(".,;:()%\"'").replace(",", "")))
        except ValueError:
            continue
    return out


@dataclass
class CaseView:
    req: Request
    row: dict[str, Any]                       # parsed output row
    agent: dict[str, Any]                     # trace["agent"] (empty for engine-only rows)
    data: EvalData
    accepted: dict[str, Any] = field(default_factory=dict)
    metrics: dict[tuple[str, str], PairMetric] = field(default_factory=dict)
    judge: dict[str, Any] | None = None       # evaluation/judge.py result; None when the judge was not run

    @property
    def funded(self) -> dict[tuple[str, str], float]:
        out: dict[tuple[str, str], float] = {}
        for a in self.row["allocations_json"]:
            k = (a["ad_variant_id"], a["scope"]["scope_id"])
            out[k] = out.get(k, 0.0) + float(a["allocation_usd"])
        return out

    @property
    def cited(self) -> set[str]:
        return {e["source_id"] for e in self.row["evidence_refs_json"]}

    def fit(self) -> dict[tuple[str, str], dict[str, Any]]:
        return {(i["ad_id"], i["scope_id"]): i for i in self.accepted.get("creative_fit") or []}


def parse_row(rec: dict[str, str]) -> dict[str, Any]:
    out: dict[str, Any] = dict(rec)
    for col in rec:
        if col.endswith("_json"):
            out[col] = json.loads(rec[col] or "[]")
    out["unallocated_budget_usd"] = float(rec["unallocated_budget_usd"])
    return out


def build_view(req: Request, rec: dict[str, str], trace: dict[str, Any], data: EvalData) -> CaseView:
    agent = trace.get("agent") or {}
    acc = agent.get("accepted_constraints") or {} if agent.get("accepted") else {}
    view = CaseView(req, parse_row(rec), agent, data, acc)
    classes = {i["report_id"]: i["class"] for i in acc.get("measurement_class") or []}
    values = {i["ad_id"]: float(i["value_usd"]) for i in acc.get("per_ad_outcome_value") or []}
    view.metrics = {k: pair_metric(req, dels, data, classes, values, k[0]) for k, dels in data.pairs(req.case_id).items()}
    return view


# ---------------- Evidence ----------------

def e_brief(v: CaseView) -> list[str]:
    """E1: the agent retrieved the brief (get_case) before deciding. N/A for engine-only rows."""
    if not v.agent.get("accepted"):
        return []
    calls = [c["name"] for c in v.agent.get("tool_calls") or []]
    return [] if "get_case" in calls else ["E1 brief not retrieved (no get_case call)"]


def e_scopes(v: CaseView) -> list[str]:
    """E2: every eligible scope of the case is cited."""
    missing = [s.scope_id for s in v.data.by_case.get(v.req.case_id, []) if s.eligible == 1 and s.scope_id not in v.cited]
    return [f"E2 eligible scope(s) not cited: {missing}"] if missing else []


def case_records(v: CaseView) -> dict[str, str | None]:
    """Every id this case may cite -> the date it became visible (None = undated)."""
    d, req = v.data, v.req
    recs: dict[str, str | None] = {req.case_id: None, req.campaign_id: None}
    dels = [x for s in d.by_case.get(req.case_id, []) for x in d.dels_by_scope[s.scope_id]]
    peers = [a for a in d.ads.values() if a.ad_source == "peer" and a.campaign_id == req.campaign_id]
    dels += [x for x in d.deliveries.values() if x.ad_id in {a.ad_id for a in peers}]
    recs.update({s.scope_id: None for s in d.by_case.get(req.case_id, [])})
    recs.update({a.ad_id: None for a in peers})
    for x in dels:
        recs[x.delivery_id], recs[x.ad_id] = x.delivery_date, None
        recs.update({r.report_id: r.reported_on for r in d.outcomes[x.delivery_id] + d.secondaries[x.delivery_id]})
        recs.update({g.segment_report_id: g.reported_on for g in d.segments[x.delivery_id]})
        recs.update({lim.limit_id: lim.reported_on for lim in d.limits.get((x.scope_id, x.ad_id), [])})
    for cid, arms in d.arms.items():
        if any(a.delivery_id in {x.delivery_id for x in dels} for a in arms):
            recs[cid] = max(a.reported_on for a in arms)
    return recs


def e_citations(v: CaseView) -> list[str]:
    """E3: each cited id exists, belongs to this case (its scopes, ads, deliveries, reports, limits, tests,
    segments, peers) and was visible on or before as_of."""
    recs, bad = case_records(v), []
    for sid in sorted(v.cited):
        if sid not in recs:
            bad.append(f"{sid} (not a record of this case)")
        elif (recs[sid] or "") > v.req.as_of:
            bad.append(f"{sid} (dated {recs[sid]} > as_of)")
    return [f"E3 unsupported citation(s): {bad}"] if bad else []


def volume(v: CaseView, dels: list[Any]) -> int:
    """Confirmed qualifying outcomes of a pair's deliveries at the cutoff (latest visible snapshot each)."""
    total = 0
    for d in dels:
        reps = [r for r in v.data.outcomes[d.delivery_id] if r.event == v.req.success_event and r.reported_on <= v.req.as_of]
        last = max(reps, key=lambda r: (r.reported_on, r.report_id), default=None)
        total += (last.count or 0) if last is not None else 0
    return total


def e_records(v: CaseView) -> list[str]:
    """E5: every record the agent recorded as singled out by the question (records ask) is cited."""
    ids = [i for a in v.accepted.get("asks") or [] if a.get("kind") == "records" for i in a.get("ids") or []]
    missing = sorted(set(ids) - v.cited)
    return [f"E5 recorded singled-out record(s) not cited: {missing}"] if missing else []


def foils(v: CaseView) -> list[tuple[str, str]]:
    """Candidate records a question may single out (heuristic; domain reason: a plan has to show why a
    better-looking option was not funded): the case's volume leader (most confirmed outcomes, eligible or not) when
    unfunded, and per funded scope the best-ranked pair that beats the funded one but was pending or had no limit in
    force. Whether the question singles them out needs reading the question, so this is a FLAG, never a FAIL:
    on the 37 samples a data-only rule agreed with gold on 8/37 and an opened-but-uncited rule on 18/37."""
    funded, out = v.funded, []
    for scope in {k[1] for k in funded}:
        best_funded = min(rank(v.req, v.metrics[k]) for k in funded if k[1] == scope and k in v.metrics)
        better = [k for k, m in v.metrics.items() if k[1] == scope and k not in funded and m.p_value is not None
                  and rank(v.req, m) < best_funded and (m.s_status != CONF or in_force(v.data, k[1], k[0], v.req.as_of) == (True, None))]
        if better:
            out.append(min(better, key=lambda k: rank(v.req, v.metrics[k])))
    pairs = {**v.data.pairs(v.req.case_id), **v.data.pairs(v.req.case_id, eligible=False)}
    vols = {k: volume(v, dels) for k, dels in pairs.items()}
    leader = max(vols, key=lambda k: vols[k], default=None)
    if leader is not None and leader not in funded and vols[leader] > 0 and leader not in out:
        out.append(leader)
    return out


def uncited_foils(v: CaseView) -> list[str]:
    """Foil candidates with neither a delivery nor the ad cited (reported as a FLAG)."""
    pairs = {**v.data.pairs(v.req.case_id), **v.data.pairs(v.req.case_id, eligible=False)}
    return [f"{a}@{s}" for a, s in foils(v) if a not in v.cited and not {d.delivery_id for d in pairs.get((a, s), [])} & v.cited]


# ---------------- Reasoning ----------------

def same(a: float | None, b: float | None) -> bool:
    return (a is None and b is None) or (a is not None and b is not None and abs(float(a) - float(b)) <= 0.01)


def r_metrics(v: CaseView) -> list[str]:
    """R1: metric rows equal the independent recomputation (key set; value, status, meets_limit)."""
    got = {(m["ad_variant_id"], m["scope"]["scope_id"]): m for m in v.row["decision_metrics_json"]}
    out = [f"R1 row set differs: missing {sorted(set(v.metrics) - set(got))}, extra {sorted(set(got) - set(v.metrics))}"] \
        if set(got) != set(v.metrics) else []
    for k, m in v.metrics.items():
        g = got.get(k)
        if g is None:
            continue
        p, s = g["primary"], g["secondary"]
        if not (same(p["value"], m.p_value) and p["status"] == m.p_status and same(s["value"], m.s_value)
                and s["status"] == m.s_status and s.get("meets_limit") == m.meets):
            out.append(f"R1 {k[0]}@{k[1]}: output ({p['value']}, {p['status']}, {s['value']}, {s['status']}, "
                       f"{s.get('meets_limit')}) vs recomputed ({m.p_value}, {m.p_status}, {m.s_value}, {m.s_status}, {m.meets})")
    return out


def stated(value: float | None, text: str) -> bool:
    """A number appears in the text at 0, 1 or 2 decimals."""
    if value is None:
        return True
    return any(abs(n - round(value, d)) < 1e-6 for n in numbers(text) for d in (0, 1, 2))


def arm_metrics(v: CaseView, comparison_id: str) -> dict[str, PairMetric]:
    classes = {i["report_id"]: i["class"] for i in v.accepted.get("measurement_class") or []}
    values = {i["ad_id"]: float(i["value_usd"]) for i in v.accepted.get("per_ad_outcome_value") or []}
    out = {}
    for arm in sorted({a.arm_id for a in v.data.arms[comparison_id]}):
        dels = [v.data.deliveries[a.delivery_id] for a in v.data.arms[comparison_id] if a.arm_id == arm]
        out[arm] = pair_metric(v.req, dels, v.data, classes, values, dels[0].ad_id)
    return out


def r_analyzed(v: CaseView) -> list[str]:
    """R2: analyzed entries name a completed test visible at as_of, its arm ids, and state each arm's pooled
    primary and secondary numbers."""
    out = []
    for c in (x for x in v.row["comparisons_json"] if x["status"] == "analyzed"):
        cid, arms = c.get("comparison_id"), v.data.arms.get(c.get("comparison_id") or "", [])
        if not arms or max(a.reported_on for a in arms) > v.req.as_of:
            out.append(f"R2 {cid}: not a completed test visible at as_of")
            continue
        per_arm = arm_metrics(v, cid)
        if sorted(c["arms"]) != sorted(per_arm):
            out.append(f"R2 {cid}: arms {c['arms']} != {sorted(per_arm)}")
        text = str(c.get("finding") or "")
        miss = [f"{arm} {x}" for arm, m in per_arm.items() for x in (m.p_value, m.s_value) if not stated(x, text)]
        if miss:
            out.append(f"R2 {cid}: finding does not state pooled number(s) {miss}")
    return out


def allowed_test_source(v: CaseView, item: dict[str, Any] | None) -> bool:
    """S16: test prices / result dates come from the question or a limit reason."""
    if not item:
        return False
    sid = str(item.get("source_id", ""))
    return sid == v.req.case_id or sid.startswith("ad-limit_")


def r_tests(v: CaseView) -> list[str]:
    """R3: a recorded test ask (accepted test_prices / test_result_date) has a proposed test; cost and deadline
    fields appear only when their inputs were accepted from the question or a limit reason; arithmetic holds."""
    from datetime import date, timedelta
    prices, timing = v.accepted.get("test_prices"), v.accepted.get("test_result_date")
    asked = {a.get("kind") for a in v.accepted.get("asks") or []}
    proposed = [c for c in v.row["comparisons_json"] if c["status"] == "proposed"]
    out = ["R3 test ask recorded but no proposed test"] if (prices or timing or asked & {"test", "prices", "result_date"}) \
        and not proposed else []
    for c in proposed:
        has_cost = any(k in c for k in ("estimated_cost_usd", "available_for_test_usd", "fits_budget"))
        if has_cost != bool(prices and allowed_test_source(v, prices)):
            out.append(f"R3 cost fields {'present without' if has_cost else 'missing despite'} accepted test prices")
        if has_cost and prices:
            est = round(float(prices["price_per_arm"]) * int(prices.get("arms") or 2) + float(prices.get("one_time_fees") or 0), 2)
            avail = v.row["unallocated_budget_usd"]
            if not (same(c.get("estimated_cost_usd"), est) and same(c.get("available_for_test_usd"), avail)
                    and c.get("fits_budget") == (est <= avail + 0.005)):
                out.append(f"R3 test arithmetic: got {c.get('estimated_cost_usd')}/{c.get('available_for_test_usd')}/"
                           f"{c.get('fits_budget')}, expected {est}/{avail}/{est <= avail + 0.005}")
        if ("fits_deadline" in c) != bool(timing and allowed_test_source(v, timing)):
            out.append("R3 fits_deadline without an accepted result date" if "fits_deadline" in c else "R3 fits_deadline missing")
        elif "fits_deadline" in c and timing:
            due = (date.fromisoformat(timing["start"]) + timedelta(days=int(timing["delivery_days"]) + int(timing["review_days"]))).isoformat()
            if c["fits_deadline"] != (due <= timing["deadline"]):
                out.append(f"R3 fits_deadline {c['fits_deadline']} but result date {due} vs deadline {timing['deadline']}")
    return out


DURATIONS: dict[str, float | None] = {}


def media_duration(path: str) -> float | None:
    import shutil
    import subprocess
    from loaders import DATASET_DIR
    if path not in DURATIONS:
        DURATIONS[path] = None
        if path.lower().endswith(".mp4") and shutil.which("ffprobe"):
            res = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1",
                                  str(DATASET_DIR / path)], capture_output=True, text=True, timeout=30)
            DURATIONS[path] = float(res.stdout.strip()) if res.stdout.strip() else None
    return DURATIONS[path]


def timestamps(reference: str) -> list[float]:
    """mm:ss(.s) values in a creative reference (the reference text, never the question)."""
    import re
    return [int(m) * 60 + float(s) for m, s in re.findall(r"\b(\d{1,2}):(\d{2}(?:\.\d+)?)\b", reference or "")]


def r_creative(v: CaseView) -> list[str]:
    """R4: creative references are real: timestamps only on video ads and inside the video's duration; a segment
    source is a visible segment of that ad's deliveries."""
    out = []
    for rec in v.row["creative_recommendations_json"]:
        ad = v.data.ads.get(rec.get("ad_variant_id") or "")
        ts = timestamps(str(rec.get("reference") or ""))
        if ts and ad is not None:
            dur = media_duration(ad.media_path)
            if dur is None and not ad.media_path.lower().endswith(".mp4"):
                out.append(f"R4 {ad.ad_id}: timestamp on a non-video creative")
            elif dur is not None and max(ts) > dur + 0.5:
                out.append(f"R4 {ad.ad_id}: timestamp {max(ts):.1f}s beyond duration {dur:.1f}s")
        src = str(rec.get("source_id") or "")
        if src.startswith("video-segment"):
            seg = next((g for d, gs in v.data.segments.items() for g in gs if g.segment_report_id == src), None)
            owner = v.data.deliveries[seg.delivery_id].ad_id if seg else None
            if seg is None or seg.reported_on > v.req.as_of or (ad is not None and owner != ad.ad_id):
                out.append(f"R4 {src}: not a visible segment of {rec.get('ad_variant_id')}")
    return out


def clauses(requirement: str) -> list[str]:
    """Requirement clauses: sentence ends, then ';', ', and', ' and ', ' with ' (the S18 clause rule)."""
    parts = [norm(requirement)]
    for sep in (". ", "? ", "! ", "; ", ", and ", " and ", " with "):
        parts = [p for part in parts for p in part.split(sep)]
    return [p.strip(" .,;:!?") for p in parts if p.strip(" .,;:!?")]


def creative_text(v: CaseView, ad_id: str) -> str:
    """What a viewer can observe: copy, CTA and the cached media description (data, read-only)."""
    from agent.media import describe_media
    ad = v.data.ads.get(ad_id)
    if ad is None:
        return ""
    media = describe_media(None, ad.media_path, [])
    return norm(" ".join(x for x in (ad.ad_copy, ad.cta, media.get("description")) if x))


def r_fit_clauses(v: CaseView) -> list[str]:
    """R5: every accepted S18 fit=true has one observation of the creative per requirement clause."""
    out = []
    for (ad, scope), it in v.fit().items():
        if it.get("fit") is not True:
            continue
        seen = creative_text(v, ad)
        given = [(norm(e.get("clause", "")).lower(), norm(e.get("evidence_quote", ""))) for e in it.get("clause_evidence") or []]
        cls = clauses(it.get("quote", ""))
        if not given and len(cls) == 1 and it.get("evidence_quote"):
            given = [(cls[0].lower(), norm(it["evidence_quote"]))]
        missing = [c for c in cls if not any((c.lower() in g or g in c.lower()) and len(ev) >= 3 and ev in seen for g, ev in given)]
        if missing:
            out.append(f"R5 {ad}@{scope} fit=true without an observation for clause(s) {missing}")
    return out


# ---------------- Decision ----------------

def d_eligible(v: CaseView) -> list[str]:
    """D1: only eligible campaign pairs of this case are funded."""
    bad = [f"{a}@{s}" for a, s in v.funded if (a, s) not in v.metrics]
    return [f"D1 funded outside eligible campaign pairs: {bad}"] if bad else []


def d_limits(v: CaseView) -> list[str]:
    """D2/D3: scope caps, in-force ad limits (incl. capacity), budget; unallocated reconciles."""
    from evaluation.recompute import limit_amount
    out, per_scope = [], {}
    for (a, s), amt in v.funded.items():
        per_scope[s] = per_scope.get(s, 0.0) + amt
        has_rows, lim = in_force(v.data, s, a, v.req.as_of)
        if has_rows and lim is None:
            out.append(f"D2 {a}@{s} funded with no limit in force")
        cap = limit_amount(lim, v.metrics[(a, s)]) if (a, s) in v.metrics else None
        if cap is not None and amt > cap + 0.01:
            out.append(f"D2 {a}@{s} ${amt:g} > ad limit ${cap:g}")
    for s, amt in per_scope.items():
        cap = v.data.scopes[s].max_spend_usd if s in v.data.scopes else None
        if cap is not None and amt > cap + 0.01:
            out.append(f"D2 {s} ${amt:g} > scope cap ${cap:g}")
    total = sum(v.funded.values())
    if total > v.req.budget_usd + 0.01:
        out.append(f"D2 ${total:g} > budget ${v.req.budget_usd:g}")
    if abs(v.req.budget_usd - total - v.row["unallocated_budget_usd"]) > 0.01:
        out.append(f"D3 unallocated ${v.row['unallocated_budget_usd']:g} != budget - allocations ${v.req.budget_usd - total:g}")
    return out


def passing(v: CaseView, k: tuple[str, str]) -> bool:
    """Fundable under S11-S13 and S18: a creative requirement in the in-force limit needs a recorded fit=true (fail
    closed: on an engine-fallback row there is no fit record, so the pair is withheld, as the engine does)."""
    m = v.metrics[k]
    has_rows, lim = in_force(v.data, k[1], k[0], v.req.as_of)
    fit = v.fit().get(k, {}).get("fit")
    return (m.p_status == CONF and m.p_value is not None and m.meets is True and not (has_rows and lim is None)
            and fit is not False and (fit is True or not needs_creative_fit(lim)))


def d_fail_open(v: CaseView) -> list[str]:
    """D4: every funded pair has a confirmed primary, meets_limit true, a limit in force and no rejected fit."""
    bad = [f"{a}@{s}" for a, s in v.funded if (a, s) in v.metrics and not passing(v, (a, s))]
    return [f"D4 fail-open allocation(s): {bad}"] if bad else []


def blocks_of(v: CaseView) -> tuple[dict[tuple[str, str], float], int | None]:
    blocks = {(i["ad_id"], i["scope_id"]): float(i["block_usd"]) for i in v.accepted.get("indivisible") or []}
    mb = v.accepted.get("max_blocks")
    return blocks, (int(mb["count"]) if mb else None)


def fmt_alloc(d: dict[tuple[str, str], float]) -> str:
    return ", ".join(f"{a}@{s} ${x:g}" for (a, s), x in d.items()) or "none"


def d_ranking(v: CaseView) -> tuple[list[str], list[str]]:
    """D5: allocations follow the S11 greedy over passing pairs. Returns (failures, flags): a passing pair the
    plan left unfunded with room still available is a FLAG (e.g. withheld for an unverified creative requirement)."""
    from evaluation.recompute import greedy
    blocks, max_blocks = blocks_of(v)
    cands = {k: m for k, m in v.metrics.items() if passing(v, k)}
    want, got = greedy(v.req, cands, v.data, blocks, max_blocks), v.funded
    if set(want) == set(got) and all(same(want[k], got[k]) for k in got):
        return [], []
    only_funded = greedy(v.req, {k: m for k, m in cands.items() if k in got}, v.data, blocks, max_blocks)
    if set(only_funded) == set(got) and all(same(only_funded[k], got[k]) for k in got):
        extra = [f"{a}@{s}" for a, s in want if (a, s) not in got]
        return [], [f"passing pair(s) not funded without a recorded reason: {extra}"] if extra else []
    return [f"D5 S11 ranking not followed: expected {fmt_alloc(want)}; got {fmt_alloc(got)}"], []


def recorded_asks(v: CaseView) -> set[str]:
    return {i for a in v.accepted.get("asks") or [] if a.get("kind") == "records" for i in a.get("ids") or []}


def judge_notes(v: CaseView) -> list[str]:
    """Judge findings, reported per case and counted in the summary but never a FLAG: on the samples gold's own rationales
    get "partly" on 30/37 and facts_not_in_row on 26/37, and the E5 judge notes (a record the question points at, quote
    verified, missing from the records ask) caught none of the 4 real evidence misses."""
    j = v.judge
    if j is None:
        return []
    if "skipped" in j or "error" in j:
        return [f"judge {'skipped' if 'skipped' in j else 'error'}: {j.get('skipped') or j.get('error')}"]
    out = [f"judge supports_plan={j['supports_plan']}"] if j.get("supports_plan") != "yes" else []
    out += [f"judge contradiction: \"{str(j['contradiction'])[:140]}\""] if j.get("contradiction") else []
    out += [f"judge facts_not_in_row: {[str(x)[:60] for x in j['facts_not_in_row']][:4]}"] if j.get("facts_not_in_row") else []
    asked = recorded_asks(v)
    for it in j.get("records_the_question_points_at") or []:
        if it["id"] not in asked:
            out.append(f"E5 judge: question points at {it['id']} (\"{str(it['quote'])[:80]}\") but the records ask omits it "
                       f"({'cited anyway' if it['id'] in v.cited else 'not cited'})")
    return out


def released(v: CaseView) -> dict[str, list[float]]:
    """Money funded on the two rules gold does not test (reporting only): S18 fit=true pairs and S12 NULL-cap pairs
    with no ad limit in force."""
    fit = [amt for k, amt in v.funded.items() if v.fit().get(k, {}).get("fit") is True]
    s12 = [amt for (a, s), amt in v.funded.items() if s in v.data.scopes and v.data.scopes[s].max_spend_usd is None
           and in_force(v.data, s, a, v.req.as_of)[1] is None]
    return {"s18_fit_true": fit, "s12_null_cap": s12}


def flags(v: CaseView) -> list[str]:
    out = []
    for (a, s), amt in v.funded.items():
        if s in v.data.scopes and v.data.scopes[s].max_spend_usd is None and in_force(v.data, s, a, v.req.as_of)[1] is None:
            out.append(f"S12 {a}@{s} ${amt:g} in a NULL-cap scope with no ad limit (untested by gold)")
    for (a, s), it in v.fit().items():
        obs = "; ".join(f"\"{e.get('evidence_quote', '')[:80]}\"" for e in it.get("clause_evidence") or []) \
            or f"\"{str(it.get('evidence_quote') or '')[:80]}\""
        out.append(f"S18 {a}@{s} fit={it.get('fit')}{' (downgraded)' if it.get('downgraded') else ''}: "
                   f"requirement \"{str(it.get('quote', ''))[:90]}\" [{it.get('source_id')}]; observation {obs}")
    for d in v.agent.get("field_dropped") or []:
        out.append(f"field_dropped {d.get('field')}: {str(d.get('reason'))[:140]}")
    out += [f"rationale_unchecked: {p[:140]}" for p in v.agent.get("rationale_unchecked") or []]
    if not v.agent:
        out.append("engine-only row (no agent trace)")
    elif v.agent.get("fallback_reason"):
        out.append(f"engine fallback: {v.agent.get('fallback_kind')}: {str(v.agent['fallback_reason'])[:120]}")
    return out


CHECKS = {"evidence": (e_brief, e_scopes, e_citations, e_records), "reasoning": (r_metrics, r_analyzed, r_tests, r_creative, r_fit_clauses),
          "decision": (d_eligible, d_limits, d_fail_open)}


def evaluate(v: CaseView) -> dict[str, Any]:
    failed = {group: [f for chk in fns for f in chk(v)] for group, fns in CHECKS.items()}
    rank_fail, rank_flags = d_ranking(v)
    failed["decision"] += rank_fail
    flg = flags(v) + rank_flags
    verdict = "FAIL" if any(failed.values()) else "FLAG" if flg else "PASS"
    first = next((f for fs in failed.values() for f in fs), None) or (flg[0] if flg else "all checks pass")
    steps = {}
    for c in v.agent.get("tool_calls") or []:
        steps.setdefault(c["step"], []).append(c["name"])
    return {"case_id": v.req.case_id, "verdict": verdict, "reason": first, "failed": failed, "flags": flg,
            "e4": uncited_foils(v), "judge": v.judge, "judge_notes": judge_notes(v), "released": released(v),
            "steps": "; ".join(f"{k}: {', '.join(n)}" for k, n in sorted(steps.items())) or "none (engine only)"}
