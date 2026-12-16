"""Gate rules for what the question asks and for creative recommendations (p3.6 decisions).

Asks: the agent records each ask with a quote verbatim from the question. test -> a proposed comparison;
prices -> estimated_cost_usd, available_for_test_usd and fits_budget on it; result_date -> fits_deadline;
records -> every listed id cited. Domain reason: when the client points at a record or asks for a test, the plan
must answer exactly that.
Rationale: 1-4 sentences, at most 300 characters (gold 127-256 chars, 1-4 sentences); every number in the rationale and
in each agent-written evidence detail matches a value in the row (allocations, metric rows, comparison costs) or one
derived in one step from those, the request, a cited record or a cited delivery's own reports at the cutoff (2-dp
rounding, $ and % formatting allowed);
every record id the rationale names is cited or is the ad/scope of a cited record or of a plan row. Domain reason: a figure or id with no source is an unsupported claim.
Creative: only alongside a proposed test, at most one entry, on one of the case's own campaign ads; reference is a
timestamp/range inside that ad's video, a copy line verbatim in that ad, an image detail sharing >= 2 content words
with that ad's cached description, or null. Domain reason: the client can only edit its own ad, and a reference must
point at something that exists in the creative.
"""
from __future__ import annotations

import re
from dataclasses import fields as dc_fields
from functools import lru_cache
from typing import Any

from agent.gate import norm, numbers_in
from agent.media import describe_media, ffprobe_duration
from agent.tools import CaseTools
from engine.case import DataIndex
from engine.comparisons import analyzed_comparisons
from loaders import DATASET_DIR, SecondaryReport, VideoSegment
from schema import OutputRow

ASK_KINDS = ("test", "prices", "result_date", "records", "timestamp", "new_creative", "order", "per_ad_value")
STOP = {"with", "that", "this", "from", "have", "into", "over", "your", "they", "them", "then", "than", "what", "when",
        "were", "been", "each", "only", "also", "shows", "show", "shown", "there", "their", "which", "where", "while"}
RANGE = re.compile(r"(\d{1,2}):(\d{2}(?:\.\d+)?)(?:\s*[-–]\s*(\d{1,2}):(\d{2}(?:\.\d+)?))?")


def check_asks(tools: CaseTools, asks: list[dict[str, Any]], row: OutputRow) -> tuple[list[str], list[dict[str, Any]]]:
    """Diffs for asks the plan does not answer, and the accepted asks (quote verified against the question)."""
    question, diffs, accepted = norm(tools.case.req.question), [], []
    cited = {r.source_id for r in row.evidence_refs_json}
    proposed = [c for c in row.comparisons_json if c.status == "proposed"]
    for a in asks:
        kind, quote = a.get("kind"), norm(str(a.get("quote", "")))
        if kind not in ASK_KINDS or len(quote) < 3 or quote not in question:
            diffs.append(f"ask_rejected: {kind} quote not found verbatim in the question")
            continue
        accepted.append(a)
        if kind == "test" and not proposed:
            diffs.append("ask_unanswered: test asked but no proposed comparison")
        if kind == "prices" and not any(c.estimated_cost_usd is not None and c.fits_budget is not None for c in proposed):
            diffs.append("ask_unanswered: prices asked; add a test_prices constraint quoting them so the engine fills cost fields")
        if kind == "result_date" and not any(c.fits_deadline is not None for c in proposed):
            diffs.append("ask_unanswered: result date asked; add a test_result_date constraint so the engine fills fits_deadline")
        if kind == "records":
            missing = [i for i in a.get("ids") or [] if i not in cited]
            if missing:
                diffs.append(f"ask_unanswered: records {missing} not cited; add each to evidence_refs with a detail")
    return diffs, accepted


def content_words(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z]{4,}", text.lower()) if w not in STOP}


def reference_ok(tools: CaseTools, ad_id: str, reference: str | None) -> str | None:
    """Why the reference does not point at something real in that ad's creative (None = ok)."""
    if reference is None or not str(reference).strip():
        return None
    ad, ref = tools.case.ads[ad_id], norm(str(reference)).strip("\"'“”")
    m = RANGE.fullmatch(ref)
    if m:
        dur = ffprobe_duration(DATASET_DIR / ad.media_path) if ad.media_path.lower().endswith(".mp4") else None
        ends = [int(m.group(1)) * 60 + float(m.group(2))] + ([int(m.group(3)) * 60 + float(m.group(4))] if m.group(3) else [])
        return None if dur is not None and max(ends) <= dur + 0.5 else "timestamp outside the ad's video"
    if ref in norm(" ".join(x for x in (ad.ad_copy, ad.cta) if x)):
        return None
    desc = describe_media(None, ad.media_path, []).get("description") or ""
    if len(content_words(ref) & content_words(desc)) >= 2:
        return None
    return "reference is not a timestamp in the video, a copy line of the ad, or an image detail of it"


def creative_violations(tools: CaseTools, row: OutputRow) -> list[tuple[int, str]]:
    """(index, reason) per creative entry that breaks the rules; index -1 for an entry-count problem."""
    recs, out = row.creative_recommendations_json, []
    own = {p.ad_id for p in tools.case.pairs + tools.case.ineligible_pairs}
    if recs and not any(c.status == "proposed" for c in row.comparisons_json):
        out.append((-1, "creative recommendation without a proposed test"))
    if len(recs) > 1:
        out.append((-1, f"{len(recs)} creative entries; write one, on the test's control ad"))
    for i, r in enumerate(recs):
        if r.ad_variant_id not in own:
            out.append((i, f"ad {r.ad_variant_id} is not one of this case's own campaign ads"))
            continue
        why = reference_ok(tools, r.ad_variant_id, r.reference)
        if why:
            out.append((i, f"{r.ad_variant_id}: {why}"))
    return out


def drop_creative(row: OutputRow, violations: list[tuple[int, str]]) -> OutputRow:
    """After the one repair: keep the plan, drop the creative entries that still break the rules."""
    if any(i == -1 for i, _ in violations):
        return row.model_copy(update={"creative_recommendations_json": []})
    bad = {i for i, _ in violations}
    keep = [r for i, r in enumerate(row.creative_recommendations_json) if i not in bad]
    return row.model_copy(update={"creative_recommendations_json": keep})


MAX_RATIONALE_CHARS, MAX_RATIONALE_SENTENCES = 300, 4   # gold: 127-256 chars, 1-4 sentences (37/37)
ID_KINDS = frozenset({"case", "campaign", "scope", "ad", "delivery", "outcome-report", "secondary-report", "ad-limit",
                      "video-segment", "ab-test"})
_ID_SEP = str.maketrans({c: " " for c in "/(),;:[]{}"})


def ids_in(text: str) -> set[str]:
    """Record ids written in free text (ad_13, delivery_391, ad-limit_01), possessives and punctuation stripped."""
    out = set()
    for tok in norm(text).lower().translate(_ID_SEP).split():
        tok = tok.strip(".'\"!?")
        tok = tok[:-2] if tok.endswith("'s") else tok
        kind, _, num = tok.rpartition("_")
        if kind in ID_KINDS and num.isdigit():
            out.add(tok)
    return out


def sentence_count(text: str) -> int:
    t = norm(text)
    return sum(1 for i, ch in enumerate(t) if ch in ".?!" and (i == len(t) - 1 or t[i + 1] == " ")) or 1


@lru_cache(maxsize=4)
def records_by_id(index: DataIndex) -> dict[str, Any]:
    ds = index.ds
    out: dict[str, Any] = {r.report_id: r for r in ds.outcome_reports + ds.secondary_reports}
    out |= {r.limit_id: r for r in ds.ad_limits} | {r.segment_report_id: r for r in ds.video_segments}
    out |= {r.delivery_id: r for r in ds.deliveries} | {r.scope_id: r for r in ds.case_scopes} | {r.ad_id: r for r in ds.ads}
    return out


def record_values(rec: Any) -> list[float]:
    """Every number a record states: numeric fields, numbers inside its text and dates, plus its own rates."""
    vals: list[float] = []
    for f in dc_fields(rec):
        x = getattr(rec, f.name)
        if isinstance(x, (int, float)) and not isinstance(x, bool):
            vals.append(float(x))
        elif isinstance(x, str) and not f.name.endswith("_id"):
            vals += numbers_in(x)
    if isinstance(rec, SecondaryReport) and rec.numerator is not None and rec.denominator:
        vals.append(rec.numerator / rec.denominator * 100)
    if isinstance(rec, VideoSegment):
        vals += [rec.segment_start_ms / 1000, rec.segment_end_ms / 1000]
        vals += [rec.cta_clicks / rec.playbacks_at_start * 100] if rec.cta_clicks is not None and rec.playbacks_at_start else []
    return vals


def cited_values(tools: CaseTools, cited: set[str]) -> list[float]:
    """Values of cited records; a cited delivery brings its own reports at the cutoff, a cited test its arms' deliveries,
    the cited campaign its brief. Post-cutoff reports never count."""
    recs, ix, as_of, vals = records_by_id(tools.index), tools.index, tools.case.req.as_of, []
    dels = {i for i in cited if i.startswith("delivery_")}
    dels |= {a.delivery_id for t in cited for a in ix.arms_by_test.get(t, [])}
    for d in dels:
        cited = cited | {r.report_id for r in ix.outcomes_by_delivery[d] + ix.secondaries_by_delivery[d]}
        cited = cited | {v.segment_report_id for v in ix.segments[d]}
    for i in cited | dels:
        rec = recs.get(i)
        if rec is not None and getattr(rec, "reported_on", "") <= as_of:
            vals += record_values(rec)
    if tools.case.req.campaign_id in cited:
        vals += numbers_in(tools.book.brief)
    return vals


def plan_values(tools: CaseTools, row: OutputRow) -> list[float]:
    """The plan's own numbers: allocations, unallocated, budget, metric rows (with outcomes per $100), totals, test costs."""
    req, alloc = tools.case.req, [a.allocation_usd for a in row.allocations_json]
    vals = alloc + [sum(alloc), row.unallocated_budget_usd, req.budget_usd, req.secondary_limit_pct]
    for m in row.decision_metrics_json:
        vals += [x for x in (m.primary.value, m.secondary.value, m.secondary.limit, m.secondary.numerator,
                             m.secondary.denominator, m.spend_usd, m.qualifying_outcomes) if x is not None]
        vals += [m.qualifying_outcomes / m.spend_usd * 100] if m.qualifying_outcomes is not None and m.spend_usd else []
    vals += row_totals(row)
    for c in row.comparisons_json:
        vals += [x for x in (c.estimated_cost_usd, c.available_for_test_usd) if x is not None]
    return [float(v) for v in vals]


def one_step(row: OutputRow, vals: list[float]) -> list[float]:
    """Values derived in one step from the plan: the difference of any two plan values, a row's value per dollar of its
    spend, and a row's rate after one more event, (numerator+1)/denominator*100. Gold writes each: "4.12 points of room"
    (10 - 5.88, case_21), "$10 to spare" (case_636), "$5.39 versus $4.70" per dollar (case_12), "a second substitution
    would put either at 9.52%" (case_28). Sums and products of arbitrary pairs are left out: with them a random integer
    up to 300 matched 92% of the time (45% with differences only), so the check would stop catching anything."""
    base, out = sorted(set(vals)), []
    for i, a in enumerate(base):
        out += [b - a for b in base[i + 1:]]
    for m in row.decision_metrics_json:
        if m.spend_usd:
            out += [x / m.spend_usd for x in (m.primary.value, m.qualifying_outcomes) if x is not None]
        if m.secondary.numerator is not None and m.secondary.denominator:
            out.append((m.secondary.numerator + 1) / m.secondary.denominator * 100)
    return out


def row_values(tools: CaseTools, row: OutputRow) -> list[float]:
    """Plan values and their one-step derivations, the request (fields, dates, question) and engine test findings."""
    req, plan = tools.case.req, plan_values(tools, row)
    vals = plan + one_step(row, plan) + [x for x in (req.outcome_value_usd, req.incentive_cost_usd) if x is not None]
    vals += numbers_in(req.as_of) + numbers_in(req.decision_deadline) + numbers_in(req.question)
    for c in analyzed_comparisons(tools.case):
        vals += numbers_in(c.finding or "")
    return vals


def row_totals(row: OutputRow) -> list[float]:
    """Column totals over the funded rows and over all rows: gold restates them ($105 spent, 37 downloads, 2 failures
    in 28 reviews; case_06, case_07). Each total is the sum of values the row already states."""
    funded = {(a.ad_variant_id, a.scope.scope_id) for a in row.allocations_json}
    out = []
    for rows in ([m for m in row.decision_metrics_json if (m.ad_variant_id, m.scope.scope_id) in funded],
                 row.decision_metrics_json):
        for get in (lambda m: m.spend_usd, lambda m: m.qualifying_outcomes, lambda m: m.secondary.numerator,
                    lambda m: m.secondary.denominator):
            xs = [get(m) for m in rows if get(m) is not None]
            out += [float(sum(xs))] if len(xs) > 1 else []
    return out


def covered_ids(tools: CaseTools, row: OutputRow, cited: set[str]) -> set[str]:
    """Ids a rationale may name: cited ones, the ad and scope of each cited record, and every pair in the plan's rows.
    Gold names ads through their delivery or metric row without citing the ad id (23/37 samples)."""
    recs, out = records_by_id(tools.index), set(cited)
    for i in cited:
        rec = recs.get(i)
        rec = recs.get(getattr(rec, "delivery_id", ""), rec)
        out |= {x for x in (getattr(rec, "ad_id", None), getattr(rec, "scope_id", None)) if x}
    for m in list(row.decision_metrics_json) + list(row.allocations_json):
        out |= {m.ad_variant_id, m.scope.scope_id}
    return out | {tools.case.req.case_id, tools.case.req.campaign_id}


def value_index(vals: list[float]) -> set[float]:
    """Each value rounded to 0, 1 and 2 decimals: a written number is supported when it is one of these."""
    return {round(abs(v), d) for v in vals for d in (0, 1, 2)}


def supported(n: float, index: set[float]) -> bool:
    return round(n, 2) in index


def rationale_problems(tools: CaseTools, row: OutputRow, engine_ids: set[str]) -> list[str]:
    """Why the rationale or an agent-written evidence detail is not grounded in the row (empty = grounded)."""
    rat, out = row.rationale, []
    if len(rat) > MAX_RATIONALE_CHARS or sentence_count(rat) > MAX_RATIONALE_SENTENCES:
        out.append(f"rationale is {len(rat)} characters / {sentence_count(rat)} sentences; write 1-4 sentences, "
                   f"at most {MAX_RATIONALE_CHARS} characters")
    cited = {r.source_id for r in row.evidence_refs_json}
    vals = value_index(row_values(tools, row) + cited_values(tools, cited))
    texts = [("rationale", rat)] + [(f"detail {r.source_id}", r.detail) for r in row.evidence_refs_json
                                    if r.source_id not in engine_ids]
    for where, text in texts:
        bad = sorted({n for n in numbers_in(text) if not supported(n, vals)})
        if bad:
            out.append(f"{where}: number(s) {[f'{n:g}' for n in bad]} match no value in the row, request or cited records")
    uncited = sorted(ids_in(rat) - covered_ids(tools, row, cited))
    if uncited:
        out.append(f"rationale names record(s) {uncited} that are neither cited nor in the plan's rows; cite them or drop them")
    return out


# ---- S18 visual clauses (p3.9d gate): what is seen must be shown by the media description ----
VISUAL_WORDS = frozenset({"video", "videos", "image", "images", "still", "stills", "shot", "shots", "frame", "frames",
                          "visible", "visibly", "shown", "show", "shows", "showing",
                          # from the S18 trigger phrases ("requires a legible", "artwork must", "only cleared render"):
                          "legible", "readable", "artwork", "render", "rendered", "photo", "picture", "graphic",
                          "capture", "seen"})


def words(text: str) -> list[str]:
    """Lower-case words by character class (no pattern matching: requirement text may come from the question)."""
    return "".join(ch.lower() if ch.isalpha() else " " for ch in text).split()


def visual_clauses(quote: str) -> set[str]:
    """Clauses (as the clause rule splits them) about what is seen: a clause with a visual word, and every later clause
    of the same sentence ("must visibly show a light upper and contrasting Swoosh"). An earlier clause keeps its own
    reading ("uses Book Now and must show the trim in the artwork": the CTA clause may cite the CTA field)."""
    from agent.gate import CLAUSE_SEPARATORS, SENTENCE_ENDS, split_on
    out: set[str] = set()
    for sentence in split_on(norm(quote), SENTENCE_ENDS):
        seen = False
        for c in (c.strip(" .,;:!?") for c in split_on(sentence, CLAUSE_SEPARATORS)):
            seen = seen or bool(VISUAL_WORDS & set(words(c)))
            if seen and c:
                out.add(c)
    return out


def section_heading(description: str, pos: int) -> str | None:
    """The bold heading (**...**) the description text at pos sits under, or None before the first heading."""
    heads = [m for m in re.finditer(r"\*\*([^*]+)\*\*", description) if m.start() <= pos]
    return heads[-1].group(1) if heads else None


def media_observation_problem(ad_media_path: str, observation: str) -> str | None:
    """Why an observation cannot show a visual clause (None = it can): it must be quoted from the cached media
    description, and when the description says part of the asset was not sampled, it must sit under a timestamped
    frame heading (a summary or "not shown" section generalises over frames nobody saw). Domain reason: placement
    approval for what viewers see needs evidence from what was seen (spot check: case_581, case_536)."""
    desc = norm(describe_media(None, ad_media_path, []).get("description") or "") if ad_media_path else ""
    obs = norm(observation)
    if not desc:
        return "no media description to observe"
    pos = desc.find(obs)
    if pos < 0:
        return "observation is not from the media description (copy or CTA cannot show what is seen)"
    if "not sampled" in desc.lower():
        head = section_heading(desc, pos)
        if head is None or not re.search(r"\d{1,2}:\d{2}", head):
            return "observation generalises over a video whose description says part was not sampled"
    return None


# S18 trigger phrases that mark the document, not a requirement: in the dataset they occur only in three header lines
# ("Signed trafficking handoff for both trial variants in this placement", "Preliminary slot spec superseded by the
# signed handoff", "Cross-check this unit against the same placement sign-off"; 60, 60 and 12 limit rows).
MARKER_PHRASES = ("slot spec", "trafficking handoff", "cross-check this unit")


def missing_requirement_sentences(source: str, quote: str) -> list[str]:
    """Sentences of the source (limit reason or question) that state a creative requirement (contain an S18 trigger
    phrase other than a document marker) but are not in the fit=true quote. Domain reason: approval is all-or-nothing,
    so quoting only the sentences one can prove is cherry-picking (case_536 dropped "A checkout capture cannot fill
    this slot.")."""
    from agent.gate import SENTENCE_ENDS, split_on
    from engine.limits import CREATIVE_REQUIREMENT_PHRASES
    phrases = [p for p in CREATIVE_REQUIREMENT_PHRASES if p not in MARKER_PHRASES]
    q = norm(quote).lower()
    out = []
    for sentence in split_on(norm(source), SENTENCE_ENDS):
        s = sentence.strip(" .!?")
        if s and any(p in s.lower() for p in phrases) and s.lower() not in q:
            out.append(s)
    return out
