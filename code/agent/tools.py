"""Read-only agent tools over one case (descriptions live in agent/prompts.py).

Every tool returns compact JSON. Rows reported after as_of are never shown. Numbers come from the
engine; the model reads text. draft_plan applies gated constraints and returns the engine plan.
"""
from __future__ import annotations

import math
from typing import Any

from agent.gate import SourceBook, parse_constraints
from agent.llm import LLM
from agent.media import describe_media
from engine.case import CaseFacts, DataIndex, PairKey
from engine.comparisons import (analyzed_comparisons, arm_pair, available_for_test_usd, estimated_cost_usd,
                                fits_budget, fits_deadline, language_credit, result_date, script_languages)
from engine.constraints import Constraints
from engine.limits import in_force_limit
from engine.pipeline import EnginePlan, compute
from engine.planner import rank_value
from engine.refs import build_refs


def pk(key: PairKey) -> str:
    return f"{key[0]}@{key[1]}"


class CaseTools:
    def __init__(self, case: CaseFacts, index: DataIndex, llm: LLM | None) -> None:
        self.case, self.index, self.llm = case, index, llm
        self.base = compute(case)
        brief = index.ds.briefs.get(case.req.campaign_id)
        self.book = SourceBook(case, brief.text if brief else "")
        self.media_usage: list[dict[str, Any]] = []
        self.peers = [a for a in index.ds.ads if a.ad_source == "peer" and a.campaign_id == case.req.campaign_id]
        self.deliveries = {d.delivery_id for p in case.pairs + case.ineligible_pairs for d in p.deliveries}
        self.deliveries |= {a.delivery_id for rows in case.tests.values() for a in rows}
        self.deliveries |= {d.delivery_id for a in self.peers for d in index.deliv_by_ad[a.ad_id]}
        self.book.notes = {r.report_id: r.measurement_definition or "" for d in self.deliveries
                           for r in index.outcomes_by_delivery[d] if r.reported_on <= case.req.as_of}

    def dispatch(self, name: str, args: dict[str, Any]) -> tuple[dict[str, Any], bool]:
        fn = getattr(self, f"t_{name}", None)
        if fn is None:
            return {"error": f"unknown tool {name}"}, True
        try:
            return fn(**args), False
        except (TypeError, KeyError, ValueError) as e:
            return {"error": f"{type(e).__name__}: {e}"}, True

    def t_get_case(self) -> dict[str, Any]:
        r = self.case.req
        return {"case_id": r.case_id, "campaign_id": r.campaign_id, "question": r.question, "as_of": r.as_of,
                "decision_deadline": r.decision_deadline, "budget_usd": r.budget_usd, "objective": r.objective,
                "success_event": r.success_event, "outcome_value_usd": r.outcome_value_usd,
                "incentive_cost_usd": r.incentive_cost_usd,
                "secondary": {"metric": r.secondary_metric, "operator": r.secondary_operator, "limit_pct": r.secondary_limit_pct},
                "brief": self.book.brief,
                "scopes": [{"scope_id": s.scope_id, "eligible": s.eligible == 1, "max_spend_usd": s.max_spend_usd,
                            "region": s.region, "country": s.country, "audience": s.audience, "platform": s.platform,
                            "channel": s.channel, "os": s.os, "language": s.language, "age_band": s.age_band}
                           for s in self.case.scopes]}

    def candidate(self, key: PairKey, ep: EnginePlan, funded: dict[PairKey, float], why: dict[PairKey, str]) -> dict[str, Any]:
        row, ev, lim = ep.rows[key], ep.evidence[key], ep.limits[key]
        pair = self.case.pair(key)
        return {"pair": pk(key), "primary": [row.primary.value, row.primary.status],
                "secondary": [row.secondary.value, row.secondary.status, row.secondary.meets_limit],
                "spend_usd": ev.spend, "outcomes": ev.outcomes,
                "deliveries": [d.delivery_id for d in pair.deliveries] if pair else [],
                "outcome_reports": ev.outcome_ids, "secondary_reports": ev.secondary_ids,
                "limit": {"limit_id": lim.in_force.limit_id if lim.in_force else None, "amount": lim.amount,
                          "flags": lim.flags}, "fundable": lim.fundable,
                "allocation_usd": funded.get(key, 0.0), "not_funded_because": why.get(key)}

    def t_get_candidates(self) -> dict[str, Any]:
        ep, obj = self.base, self.case.req.objective
        funded = {f.key: f.amount for f in ep.decision.funded}
        why = dict(ep.decision.rejected)
        def order(k: PairKey) -> float:
            r = ep.rows[k]
            return rank_value(obj, r, ep.evidence[k]) if r.primary.value is not None else math.inf
        keys = sorted(ep.rows, key=order)
        return {"ranked_by": "objective per dollar (best first)",
                "pairs": [self.candidate(k, ep, funded, why) for k in keys],
                "ineligible_pairs": [{"pair": pk(p.key), "deliveries": [d.delivery_id for d in p.deliveries]}
                                     for p in self.case.ineligible_pairs],
                "engine_plan": {"allocations": {pk(k): v for k, v in funded.items()},
                                "unallocated_usd": ep.decision.unallocated, "reason": ep.decision.unallocated_reason}}

    def t_get_reports(self, delivery_id: str) -> dict[str, Any]:
        if delivery_id not in self.deliveries:
            return {"error": "unknown delivery for this case"}
        as_of, d = self.case.req.as_of, self.case.deliveries[delivery_id]
        outs = [r for r in self.index.outcomes_by_delivery[delivery_id] if r.reported_on <= as_of]
        secs = [r for r in self.index.secondaries_by_delivery[delivery_id] if r.reported_on <= as_of]
        latest = {max((x for x in outs if x.event == e), key=lambda x: (x.reported_on, x.report_id)).report_id
                  for e in {x.event for x in outs}}
        latest |= {max((x for x in secs if x.metric == m), key=lambda x: (x.reported_on, x.report_id)).report_id
                   for m in {x.metric for x in secs}}
        return {"delivery": {"delivery_id": d.delivery_id, "ad_id": d.ad_id, "scope_id": d.scope_id, "date": d.delivery_date,
                             "spend_usd": d.spend_usd, "impressions": d.impressions, "clicks": d.clicks,
                             "interactions": d.interactions, "video_starts": d.video_starts},
                "outcome_snapshots": [{"report_id": r.report_id, "event": r.event, "stage": r.stage, "count": r.count,
                                       "reported_on": r.reported_on, "settles_on": r.settles_on, "latest": r.report_id in latest,
                                       "measurement_definition": r.measurement_definition} for r in outs],
                "secondary_snapshots": [{"report_id": r.report_id, "metric": r.metric, "numerator": r.numerator,
                                         "denominator": r.denominator, "window_days": r.window_days, "reported_on": r.reported_on,
                                         "settles_on": r.settles_on, "latest": r.report_id in latest} for r in secs]}

    def t_get_limits(self, scope_id: str, ad_id: str) -> dict[str, Any]:
        rows = [r for r in self.case.limits.get((ad_id, scope_id), []) if r.reported_on <= self.case.req.as_of]
        if not rows:
            return {"error": "no limits visible for this pair"}
        _, live = in_force_limit(rows, self.case.req.as_of)
        return {"pair": f"{ad_id}@{scope_id}", "revisions": [
            {"limit_id": r.limit_id, "max_spend_usd": r.max_spend_usd, "remaining_capacity": r.remaining_capacity,
             "effective_on": r.effective_on, "reported_on": r.reported_on,
             "in_force": live is not None and r.limit_id == live.limit_id, "reason": r.reason} for r in rows]}

    def t_get_comparisons(self) -> dict[str, Any]:
        tests = []
        for comp in analyzed_comparisons(self.case):
            rows = self.case.tests[comp.comparison_id or ""]
            arms = []
            for arm in comp.arms:
                arm_rows = [r for r in rows if r.arm_id == arm]
                pair = arm_pair(self.case, arm_rows)
                scope = self.case.scope_by_id.get(pair.scope_id)
                arms.append({"arm_id": arm, "ad_id": pair.ad_id, "scope_id": pair.scope_id,
                             "deliveries": [r.delivery_id for r in arm_rows],
                             "copy_script_languages": sorted(script_languages(self.case.ads[pair.ad_id].ad_copy)),
                             "audience_language": scope.language if scope else None,
                             "assignment": arm_rows[0].assignment_method, "changed_element": arm_rows[0].changed_element,
                             "held_fixed": arm_rows[0].held_fixed})
            credit = language_credit([set(a["copy_script_languages"]) for a in arms], [a["audience_language"] for a in arms])
            tests.append({"engine_entry": comp.model_dump(exclude_none=True), "arms": arms,
                          "language_credit_s20": credit})
        return {"tests": tests}

    def creative_ads(self) -> set[str]:
        ads = {p.ad_id for p in self.case.pairs + self.case.ineligible_pairs} | {a.ad_id for a in self.peers}
        return ads | {self.case.deliveries[r.delivery_id].ad_id for rows in self.case.tests.values() for r in rows}

    def t_inspect_creative(self, ad_id: str, start_ms: int | None = None, end_ms: int | None = None) -> dict[str, Any]:
        if ad_id not in self.creative_ads():
            return {"error": "ad not linked to this case"}
        ad, as_of = self.case.ads[ad_id], self.case.req.as_of
        all_dels = self.index.deliv_by_ad[ad_id]
        bounds = sorted({b for d in all_dels for v in self.index.segments.get(d.delivery_id, [])
                         for b in (v.segment_start_ms, v.segment_end_ms)})
        media = describe_media(self.llm, ad.media_path, bounds)
        if media.get("fresh") and media.get("usage"):
            self.media_usage.append(media["usage"])
        lo, hi = start_ms if start_ms is not None else 0, end_ms if end_ms is not None else 10 ** 9
        segs = [v for d in all_dels if d.delivery_id in self.deliveries for v in self.index.segments.get(d.delivery_id, [])
                if v.reported_on <= as_of and v.segment_end_ms > lo and v.segment_start_ms < hi]
        seg_out = [{"segment_report_id": v.segment_report_id, "delivery_id": v.delivery_id, "window_ms": [v.segment_start_ms, v.segment_end_ms],
                    "playbacks_at_start": v.playbacks_at_start, "playbacks_at_end": v.playbacks_at_end,
                    "cta_clicks": v.cta_clicks} for v in segs]
        result = {"ad_id": ad_id, "brand": ad.brand, "ad_source": ad.ad_source, "copy": ad.ad_copy, "cta": ad.cta,
                  "media_path": ad.media_path, "copy_script_languages": sorted(script_languages(ad.ad_copy)),
                  "media": {k: v for k, v in media.items() if k not in ("usage", "fresh", "replayed")}, "segments": seg_out}
        self.book.inspected[ad_id] = " ".join(str(x) for x in (ad.ad_copy, ad.cta, media.get("description"),
                                                               [s["window_ms"] for s in seg_out]) if x)
        return result

    def t_get_peer_benchmarks(self) -> dict[str, Any]:
        req, as_of = self.case.req, self.case.req.as_of
        client_aud = {s.audience for s in self.case.eligible_scopes}
        peers = []
        for ad in self.peers:
            for d in self.index.deliv_by_ad[ad.ad_id]:
                scope = self.index.scope_by_id.get(d.scope_id)
                outs = [r for r in self.index.outcomes_by_delivery[d.delivery_id] if r.reported_on <= as_of]
                secs = [r for r in self.index.secondaries_by_delivery[d.delivery_id] if r.reported_on <= as_of]
                peers.append({"ad_id": ad.ad_id, "brand": ad.brand, "delivery_id": d.delivery_id, "date": d.delivery_date,
                              "spend_usd": d.spend_usd, "audience": scope.audience if scope else None,
                              "outcomes": [[r.report_id, r.event, r.count, r.measurement_definition] for r in outs],
                              "secondary": [[r.report_id, r.metric, r.numerator, r.denominator, r.window_days] for r in secs],
                              "comparable": {"goal": any(r.event == req.success_event for r in outs),
                                             "audience": bool(scope and scope.audience in client_aud),
                                             "window": any(r.metric == req.secondary_metric for r in secs)}})
        return {"peers": peers, "rule": "benchmark only if goal, audience and window are all comparable; never funded"}

    def test_math(self, c: Constraints, unallocated: float) -> dict[str, Any]:
        out: dict[str, Any] = {"available_for_test_usd": available_for_test_usd(unallocated)}
        if c.test_prices:
            est = estimated_cost_usd(c.test_prices.price_per_arm, c.test_prices.arms, c.test_prices.one_time_fees)
            out.update(estimated_cost_usd=est, fits_budget=fits_budget(est, out["available_for_test_usd"]))
        if c.test_timing:
            t = c.test_timing
            out.update(result_date=result_date(t.start, t.delivery_days, t.review_days),
                       fits_deadline=fits_deadline(t.start, t.delivery_days, t.review_days, t.deadline))
        return out

    def plan_under(self, raw: dict[str, Any] | None) -> tuple[Constraints, list[str], dict[str, Any], EnginePlan]:
        try:
            c, rejected, accepted = parse_constraints(raw, self.book)
        except (TypeError, KeyError, ValueError) as e:
            c, rejected, accepted = Constraints(), [f"malformed constraints: {type(e).__name__}: {e}"], {}
        return c, rejected, accepted, compute(self.case, c)

    def t_draft_plan(self, constraints: dict[str, Any] | None = None) -> dict[str, Any]:
        c, rejected, _, ep = self.plan_under(constraints)
        comps = analyzed_comparisons(self.case)
        refs = build_refs(self.case, ep.evidence, ep.limits, ep.decision, comps)
        return {"rejected_constraints": rejected,
                "allocations_json": [{"ad_variant_id": f.key[0], "scope": {"scope_id": f.key[1]}, "allocation_usd": f.amount}
                                     for f in ep.decision.funded],
                "unallocated_budget_usd": ep.decision.unallocated,
                "not_funded": {pk(k): why for k, why in ep.decision.rejected},
                "decision_metrics_json": [r.model_dump(mode="json") for r in ep.rows.values()],
                "analyzed_comparisons": [x.model_dump(exclude_none=True) for x in comps],
                "engine_evidence_refs": [r.model_dump() for r in refs],
                "test_arithmetic": self.test_math(c, ep.decision.unallocated)}
