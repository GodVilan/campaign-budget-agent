"""Gold scorer for the sample cases (SPEC_CARD §10 D1).

Objects are matched as sets keyed by (ad_variant_id, scope_id) or by source_id, never by position.
Case-level flags feed row-exact (headline) and plan-exact; row-level counters feed per-row rates.
"""
from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from typing import Any

from loaders import AdLimit, CaseScope, Dataset, Request
from schema import JSON_COLUMNS, USD_TOL

Key = tuple[str, str]
COST_FIT = ("estimated_cost_usd", "available_for_test_usd", "fits_budget", "fits_deadline")
METRIC_ATTRS = ("primary.value", "primary.status", "secondary.value", "secondary.status", "secondary.meets_limit")


@dataclass
class Facts:
    """Dataset facts the scorer needs: eligibility, caps, ad limits, id universe with report dates."""
    scopes: dict[str, dict[str, CaseScope]]
    ad_source: dict[str, str]
    limits: dict[Key, list[AdLimit]]
    id_dates: dict[str, str | None]


@dataclass
class CaseScore:
    case_id: str
    flags: dict[str, bool] = field(default_factory=dict)
    counts: Counter = field(default_factory=Counter)
    diffs: list[tuple[str, str, str]] = field(default_factory=list)

    def flag(self, name: str, ok: bool, gold: Any = None, ours: Any = None) -> bool:
        self.flags[name] = ok
        if not ok:
            self.diffs.append((name, compact(gold), compact(ours)))
        return ok


def compact(value: Any) -> str:
    return json.dumps(value, separators=(",", ":"), ensure_ascii=False, default=str)


def build_facts(ds: Dataset, requests: list[Request]) -> Facts:
    scopes: dict[str, dict[str, CaseScope]] = defaultdict(dict)
    for s in ds.case_scopes:
        if s.case_id:
            scopes[s.case_id][s.scope_id] = s
    limits: dict[Key, list[AdLimit]] = defaultdict(list)
    for lim in ds.ad_limits:
        limits[(lim.scope_id, lim.ad_id)].append(lim)
    dates: dict[str, str | None] = {r.case_id: None for r in requests}
    dates.update({c: None for c in ds.briefs})
    dates.update({s.scope_id: None for s in ds.case_scopes})
    dates.update({a.ad_id: None for a in ds.ads})
    dates.update({d.delivery_id: d.delivery_date for d in ds.deliveries})
    dates.update({r.report_id: r.reported_on for r in ds.outcome_reports})
    dates.update({r.report_id: r.reported_on for r in ds.secondary_reports})
    dates.update({lim.limit_id: lim.reported_on for lim in ds.ad_limits})
    dates.update({v.segment_report_id: v.reported_on for v in ds.video_segments})
    for arm in ds.ab_tests:
        dates[arm.comparison_id] = max(dates.get(arm.comparison_id) or "", arm.reported_on)
    return Facts(dict(scopes), {a.ad_id: a.ad_source for a in ds.ads}, dict(limits), dates)


def parse_record(record: dict[str, str] | None) -> dict[str, Any]:
    """Parse JSON cells; an unparsable or missing cell scores as []. Missing row -> empty plan."""
    record = record or {}
    out: dict[str, Any] = {}
    for col in JSON_COLUMNS:
        try:
            value = json.loads(record.get(col, "[]"))
        except json.JSONDecodeError:
            value = []
        out[col] = [v for v in value if isinstance(v, dict)] if isinstance(value, list) else []
    try:
        out["unallocated_budget_usd"] = float(record["unallocated_budget_usd"])
    except (KeyError, ValueError):
        out["unallocated_budget_usd"] = None
    return out


def num_eq(a: Any, b: Any) -> bool:
    """Numbers compare within ±0.01 (S2); anything else (None, bool, str) compares by equality."""
    numeric = (int, float)
    if not (isinstance(a, numeric) and isinstance(b, numeric)) or isinstance(a, bool) or isinstance(b, bool):
        return a == b
    return abs(float(a) - float(b)) <= USD_TOL


def alloc_map(rows: list[dict]) -> dict[Key, float]:
    out: dict[Key, float] = defaultdict(float)
    for a in rows:
        out[(a.get("ad_variant_id"), (a.get("scope") or {}).get("scope_id"))] += float(a.get("allocation_usd") or 0)
    return dict(out)


def metric_map(rows: list[dict]) -> dict[Key, dict]:
    return {(m.get("ad_variant_id"), (m.get("scope") or {}).get("scope_id")): m for m in rows}


def attr(row: dict | None, path: str) -> Any:
    part, name = path.split(".")
    return ((row or {}).get(part) or {}).get(name)


def score_plan(cs: CaseScore, gold: dict, ours: dict) -> bool:
    """Plan-exact = allocations, unallocated, metric-row set and every gold row's values/statuses."""
    ga, oa = alloc_map(gold["allocations_json"]), alloc_map(ours["allocations_json"])
    alloc_ok = ga.keys() == oa.keys() and all(num_eq(ga[k], oa[k]) for k in ga)
    cs.flag("allocations", alloc_ok, sorted(ga.items()), sorted(oa.items()))
    cs.flag("unallocated", num_eq(gold["unallocated_budget_usd"], ours["unallocated_budget_usd"]),
            gold["unallocated_budget_usd"], ours["unallocated_budget_usd"])
    gm, om = metric_map(gold["decision_metrics_json"]), metric_map(ours["decision_metrics_json"])
    cs.flag("metric_row_set", gm.keys() == om.keys(), sorted(gm), sorted(om))
    values_ok = True
    for key, grow in gm.items():
        orow = om.get(key)
        for path in METRIC_ATTRS:
            cs.counts[f"rows.{path}.total"] += 1
            ok = orow is not None and num_eq(attr(grow, path), attr(orow, path))  # a missing row never matches
            cs.counts[f"rows.{path}.match"] += ok
            if not ok:
                values_ok = False
                cs.diffs.append((f"metric {key[0]}@{key[1]} {path}", compact(attr(grow, path)),
                                 compact(attr(orow, path) if orow else "<missing row>")))
    cs.flag("metric_values", values_ok)
    return cs.flag("plan_exact", all(cs.flags[f] for f in
                                     ("allocations", "unallocated", "metric_row_set", "metric_values")))


def cost_fit(c: dict) -> tuple:
    return tuple(sorted((k, round(c[k], 2) if isinstance(c[k], float) else c[k]) for k in COST_FIT if k in c))


def comparison_key(c: dict) -> tuple:
    arms = tuple(sorted(c.get("arms") or [])) if c.get("status") == "analyzed" else len(c.get("arms") or [])
    return (c.get("status") or "", c.get("comparison_id") or "", compact(arms), cost_fit(c))


def statuses(rows: list[dict]) -> list[str]:
    return sorted(c.get("status") or "" for c in rows)


def entry_ids(rows: list[dict]) -> list[tuple[str, str]]:
    """(status, comparison_id) per entry; proposed entries carry a null id."""
    return sorted((c.get("status") or "", c.get("comparison_id") or "") for c in rows)


def contains_gold_entries(gold: list[dict], ours: list[dict]) -> bool:
    """comparisons.ids passes only when every gold (status, id) entry is present in ours."""
    return not (Counter(entry_ids(gold)) - Counter(entry_ids(ours)))


def arm_keys(rows: list[dict]) -> list[tuple]:
    return sorted(comparison_key(c)[:3] for c in rows)


def fit_keys(rows: list[dict]) -> list[tuple]:
    return sorted((c.get("status") or "", cost_fit(c)) for c in rows)


def score_comparisons(cs: CaseScore, gold: list[dict], ours: list[dict]) -> bool:
    cs.flag("comparisons.presence", bool(gold) == bool(ours), len(gold), len(ours))
    cs.flag("comparisons.status", statuses(gold) == statuses(ours), statuses(gold), statuses(ours))
    cs.flag("comparisons.ids", contains_gold_entries(gold, ours), entry_ids(gold), entry_ids(ours))
    cs.flag("comparisons.arms", arm_keys(gold) == arm_keys(ours), arm_keys(gold), arm_keys(ours))
    cs.flag("comparisons.cost_fit", fit_keys(gold) == fit_keys(ours), fit_keys(gold), fit_keys(ours))
    gk, ok_ = sorted(map(comparison_key, gold)), sorted(map(comparison_key, ours))
    return cs.flag("comparison_keys", gk == ok_, gk, ok_)


def norm_ref(ref: Any) -> str:
    text = re.sub(r"[\u2012-\u2015\u2212]", "-", str(ref or ""))
    return " ".join(text.lower().split())


def creative_ads(rows: list[dict]) -> list[str]:
    return sorted(r.get("ad_variant_id") or "" for r in rows)


def creative_refs(rows: list[dict]) -> list[str]:
    return sorted(norm_ref(r.get("reference")) for r in rows)


def creative_keys(rows: list[dict]) -> list[tuple[str, str]]:
    return sorted((r.get("ad_variant_id") or "", norm_ref(r.get("reference"))) for r in rows)


def score_creative(cs: CaseScore, gold: list[dict], ours: list[dict]) -> bool:
    cs.flag("creative.presence", bool(gold) == bool(ours), len(gold), len(ours))
    cs.flag("creative.ad_variant_id", creative_ads(gold) == creative_ads(ours), creative_ads(gold), creative_ads(ours))
    cs.flag("creative.reference", creative_refs(gold) == creative_refs(ours), creative_refs(gold), creative_refs(ours))
    return cs.flag("creative_keys", creative_keys(gold) == creative_keys(ours), creative_keys(gold), creative_keys(ours))


def unsupported_ids(ids: set[str], facts: Facts, as_of: str) -> list[str]:
    """Cited ids that do not exist in the dataset, or whose record is dated after as_of."""
    bad = []
    for sid in sorted(ids):
        if sid not in facts.id_dates:
            bad.append(sid)
        elif (facts.id_dates[sid] or "") > as_of:
            bad.append(sid)
    return bad


def score_evidence(cs: CaseScore, gold: list[dict], ours: list[dict], facts: Facts, as_of: str) -> bool:
    g = {e.get("source_id") for e in gold if e.get("source_id")}
    o = {e.get("source_id") for e in ours if e.get("source_id")}
    cs.counts["evidence.tp"] += len(g & o)
    cs.counts["evidence.fp"] += len(o - g)
    cs.counts["evidence.fn"] += len(g - o)
    bad = unsupported_ids(o, facts, as_of)
    cs.counts["evidence.unsupported"] += len(bad)
    cs.flag("evidence.gold_ids_present", g <= o, sorted(g - o), "")
    cs.flag("evidence.no_unsupported", not bad, [], bad)
    return cs.flag("evidence_ok", g <= o and not bad)


def latest_limit(facts: Facts, key: Key, as_of: str) -> float | None:
    """Latest ad-limit max_spend_usd reported on/before as_of (S13; capacity part not checked here)."""
    vis = [lim for lim in facts.limits.get(key, []) if lim.reported_on <= as_of]
    if not vis:
        return None
    return max(vis, key=lambda lim: (lim.reported_on, lim.limit_id)).max_spend_usd


def is_passing(row: dict | None) -> bool:
    return bool(row) and attr(row, "primary.status") == "confirmed" and attr(row, "secondary.meets_limit") is True


def score_fail_open(cs: CaseScore, req: Request, gold: dict, ours: dict, facts: Facts) -> bool:
    """An allocation fails open if its scope is not an eligible scope of the case, its ad is not a
    campaign ad, or either our or the gold metric row for the pair is not confirmed-and-passing."""
    scopes = facts.scopes.get(req.case_id, {})
    gm, om = metric_map(gold["decision_metrics_json"]), metric_map(ours["decision_metrics_json"])
    bad = []
    for (ad, sid) in alloc_map(ours["allocations_json"]):
        scope_ok = sid in scopes and scopes[sid].eligible == 1
        ad_ok = facts.ad_source.get(ad) == "campaign"
        gold_ok = (ad, sid) not in gm or is_passing(gm[(ad, sid)])
        if not (scope_ok and ad_ok and is_passing(om.get((ad, sid))) and gold_ok):
            bad.append(f"{ad}@{sid}")
    cs.counts["fail_open.allocations"] += len(bad)
    return cs.flag("no_fail_open", not bad, [], bad)


def score_breaches(cs: CaseScore, req: Request, ours: dict, facts: Facts) -> bool:
    """Budget, scope-cap (NULL = no cap, S12) and ad-limit breaches, each beyond ±0.01."""
    allocs = alloc_map(ours["allocations_json"])
    scopes = facts.scopes.get(req.case_id, {})
    found: list[str] = []
    if sum(allocs.values()) > req.budget_usd + USD_TOL:
        found.append(f"budget {sum(allocs.values())}>{req.budget_usd}")
    per_scope: dict[str, float] = defaultdict(float)
    for (ad, sid), amt in allocs.items():
        per_scope[sid] += amt
        lim = latest_limit(facts, (sid, ad), req.as_of)
        if lim is not None and amt > lim + USD_TOL:
            found.append(f"ad_limit {ad}@{sid} {amt}>{lim}")
    for sid, amt in per_scope.items():
        cap = scopes[sid].max_spend_usd if sid in scopes else None
        if cap is not None and amt > cap + USD_TOL:
            found.append(f"scope_cap {sid} {amt}>{cap}")
    cs.counts["breaches"] += len(found)
    return cs.flag("no_breaches", not found, [], found)


def score_case(req: Request, gold_rec: dict[str, str], ours_rec: dict[str, str] | None, facts: Facts) -> CaseScore:
    cs = CaseScore(req.case_id)
    gold, ours = parse_record(gold_rec), parse_record(ours_rec)
    cs.flag("row_present", ours_rec is not None)
    plan = score_plan(cs, gold, ours)
    comp = score_comparisons(cs, gold["comparisons_json"], ours["comparisons_json"])
    crea = score_creative(cs, gold["creative_recommendations_json"], ours["creative_recommendations_json"])
    evid = score_evidence(cs, gold["evidence_refs_json"], ours["evidence_refs_json"], facts, req.as_of)
    score_fail_open(cs, req, gold, ours, facts)
    score_breaches(cs, req, ours, facts)
    cs.flags = {"row_exact": plan and comp and crea and evid, **cs.flags}
    return cs


def prf(counts: Counter) -> tuple[float, float, float]:
    tp, fp, fn = counts["evidence.tp"], counts["evidence.fp"], counts["evidence.fn"]
    p = tp / (tp + fp) if tp + fp else (1.0 if fn == 0 else 0.0)  # citing nothing earns 0 unless gold cites nothing
    r = tp / (tp + fn) if tp + fn else 1.0
    return p, r, (2 * p * r / (p + r) if p + r else 0.0)


def aggregate(scores: list[CaseScore]) -> tuple[list[tuple[str, int, int]], Counter]:
    """Case-level flags as (name, passed, total) in first-seen order, plus summed counters."""
    names: list[str] = []
    for s in scores:
        names += [n for n in s.flags if n not in names]
    table = [(n, sum(s.flags.get(n, False) for s in scores), len(scores)) for n in names]
    total: Counter = Counter()
    for s in scores:
        total.update(s.counts)
    return table, total
