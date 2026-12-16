"""Gate for agent constraints: every reading must quote its source verbatim (D3).

Sources: case id -> question; campaign id -> brief; limit id -> visible limit reason on a case pair;
report id -> visible measurement note on a case delivery; ad id -> copy, CTA and (once inspected)
media description; comparison id -> test design text. creative_fit=true also needs an evidence quote
from an inspect_creative result for that same ad. Rejected items never reach the engine.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from engine.case import CaseFacts
from engine.constraints import MEASUREMENT_CLASSES, Constraints, TestPrices, TestTiming

_TRANSLATE = str.maketrans({"‘": "'", "’": "'", "“": '"', "”": '"', "–": "-", "—": "-",
                            "−": "-", " ": " "})


def norm(text: str) -> str:
    return " ".join(text.translate(_TRANSLATE).split())


def numbers_in(text: str) -> list[float]:
    """Numbers written in a quoted span ($22, 6.10, 1,250) - tokenised, no pattern matching."""
    out = []
    for token in norm(text).replace("$", " ").replace("/", " ").replace("-", " ").split():
        token = token.strip(".,;:()%\"'").replace(",", "")
        try:
            out.append(float(token))
        except ValueError:
            continue
    return out


@dataclass
class SourceBook:
    """Text of every source the agent may quote, scoped to this case and its cutoff."""
    case: CaseFacts
    brief: str
    inspected: dict[str, str] = field(default_factory=dict)   # ad_id -> inspect_creative text seen this case
    notes: dict[str, str] = field(default_factory=dict)       # report_id -> visible note on any case delivery, any event

    def text(self, source_id: str) -> str | None:
        req = self.case.req
        if source_id == req.case_id:
            return req.question
        if source_id == req.campaign_id:
            return self.brief
        for rows in self.case.limits.values():
            for lim in rows:
                if lim.limit_id == source_id and lim.reported_on <= req.as_of:
                    return lim.reason
        if source_id in self.notes:  # funnel/placeholder notes too, not only the decision event's reports
            return self.notes[source_id]
        for reps in self.case.outcomes.values():
            for r in reps:
                if r.report_id == source_id and r.reported_on <= req.as_of:
                    return r.measurement_definition or ""
        if source_id in self.case.tests:
            return " ".join(f"{a.assignment_method} {a.changed_element} {a.held_fixed}" for a in self.case.tests[source_id])
        ad = self.case.ads.get(source_id)
        if ad is not None:
            return " ".join(x for x in (ad.ad_copy, ad.cta, self.inspected.get(source_id)) if x)
        return None

    def quoted(self, item: dict[str, Any]) -> str | None:
        """Why the quote fails, or None when it is found verbatim (whitespace/quote marks normalised)."""
        quote, sid = str(item.get("quote") or ""), str(item.get("source_id") or "")
        src = self.text(sid)
        if src is None:
            return f"unknown or post-cutoff source {sid!r}"
        if len(norm(quote)) < 3 or norm(quote) not in norm(src):
            return f"quote not found verbatim in {sid}"
        return None


def value_in_quote(value: float, quote: str) -> bool:
    return any(abs(v - value) < 0.005 for v in numbers_in(quote))


CLAUSE_SEPARATORS = ("; ", ", and ", " and ", " with ")
SENTENCE_ENDS = (". ", "? ", "! ")


def split_on(text: str, seps: tuple[str, ...]) -> list[str]:
    parts = [text]
    for sep in seps:
        parts = [p for part in parts for p in part.split(sep)]
    return parts


def requirement_clauses(quote: str) -> list[str]:
    """S18 clause rule: sentences, then coordinated parts ("a light upper and contrasting Swoosh" -> 2 clauses).
    Domain reason: placement approval is all-or-nothing, so every part needs its own observation."""
    out = []
    for sentence in split_on(norm(quote), SENTENCE_ENDS):
        out += [c.strip(" .,;:!?") for c in split_on(sentence, CLAUSE_SEPARATORS)]
    return [c for c in out if c]


def whole_sentences(quote: str, source: str) -> bool:
    """The requirement must be quoted as whole sentences, so no clause can be left out by trimming the quote."""
    q, src = norm(quote).rstrip(), norm(source)
    i = src.find(q)
    if i < 0:
        return False
    starts = i == 0 or src[:i].endswith(SENTENCE_ENDS) or src[i - 1] in "\"“"
    ends = i + len(q) == len(src) or q[-1:] in ".!?\"”"
    return starts and ends


def clause_coverage(book: SourceBook, it: dict[str, Any]) -> list[str]:
    """Clauses of the quoted requirement that lack a verified observation of the creative (empty = all covered)."""
    seen = norm(book.inspected.get(it.get("ad_id", ""), ""))
    given = [(norm(str(e.get("clause", ""))).lower(), norm(str(e.get("evidence_quote", ""))))
             for e in it.get("clause_evidence") or [] if isinstance(e, dict)]
    from agent.rules import media_observation_problem, visual_clauses  # rules imports gate; import here
    clauses = requirement_clauses(str(it.get("quote", "")))
    if not given and len(clauses) == 1 and it.get("evidence_quote"):
        given = [(clauses[0].lower(), norm(str(it["evidence_quote"])))]
    visual, ad = visual_clauses(str(it.get("quote", ""))), book.case.ads.get(it.get("ad_id", ""))
    media = ad.media_path if ad is not None else ""
    missing = []
    for cl in clauses:
        ok = any((cl.lower() in g or g in cl.lower()) and len(g) >= 3 and len(ev) >= 3 and ev in seen
                 and (cl not in visual or media_observation_problem(media, ev) is None) for g, ev in given)
        if not ok:
            missing.append(f"{cl} (needs a media observation)" if cl in visual else cl)
    return missing


def apply_clause_rule(book: SourceBook, items: list[dict[str, Any]], notes: list[str]) -> list[dict[str, Any]]:
    """fit=true stands only if the requirement is whole sentences and every clause has an observation; else fit=false."""
    out = []
    for it in items:
        if it.get("fit") is True:
            from agent.rules import missing_requirement_sentences  # rules imports gate; import here
            src, quote = book.text(str(it.get("source_id", ""))) or "", str(it.get("quote", ""))
            left_out = missing_requirement_sentences(src, quote)
            why = ("requirement not quoted as whole sentences" if not whole_sentences(quote, src) else
                   f"requirement sentence(s) left out of the quote: {left_out}" if left_out else None)
            missing = [] if why else clause_coverage(book, it)
            if why or missing:
                reason = why or f"no observation for clause(s): {missing}"
                notes.append(f"creative_fit {it.get('ad_id')}@{it.get('scope_id')} downgraded to fit=false: {reason}")
                it = {**it, "fit": False, "downgraded": reason}
        out.append(it)
    return out


def pair_known(book: SourceBook, ad_id: str, scope_id: str) -> bool:
    return book.case.pair((ad_id, scope_id)) is not None


def check_fit(book: SourceBook, it: dict[str, Any]) -> str | None:
    """S18: the requirement is quoted from a limit reason (or the question); fit=true needs creative evidence."""
    if not pair_known(book, it.get("ad_id", ""), it.get("scope_id", "")):
        return "creative_fit pair is not an eligible pair of this case"
    if it.get("fit") is True and book.inspected.get(it.get("ad_id", "")) is None:
        return "creative_fit=true needs inspect_creative on that ad first"
    return None


def check_value(book: SourceBook, it: dict[str, Any]) -> str | None:
    if not any(p.ad_id == it.get("ad_id") for p in book.case.pairs):
        return "per_ad_outcome_value ad is not on an eligible pair"
    return None if value_in_quote(float(it.get("value_usd", -1)), str(it.get("quote", ""))) else "value_usd not in quote"


def check_class(book: SourceBook, it: dict[str, Any]) -> str | None:
    if it.get("class") not in MEASUREMENT_CLASSES:
        return "unknown measurement class"
    return None if it.get("source_id") == it.get("report_id") else "measurement_class must quote its own report"


def check_block(book: SourceBook, it: dict[str, Any]) -> str | None:
    if not pair_known(book, it.get("ad_id", ""), it.get("scope_id", "")):
        return "indivisible pair is not an eligible pair of this case"
    return None if value_in_quote(float(it.get("block_usd", -1)), str(it.get("quote", ""))) else "block_usd not in quote"


CHECKS = {"creative_fit": check_fit, "per_ad_outcome_value": check_value, "measurement_class": check_class,
          "indivisible": check_block}


def screen(book: SourceBook, kind: str, items: list[dict[str, Any]], rejected: list[str]) -> list[dict[str, Any]]:
    """Quote check, then the kind-specific check; failures are reported back to the agent."""
    ok = []
    for it in items:
        why = book.quoted(it) or (CHECKS[kind](book, it) if kind in CHECKS else None)
        if why:
            rejected.append(f"{kind} {json_brief(it)}: {why}")
        else:
            ok.append(it)
    return ok


def json_brief(it: dict[str, Any]) -> str:
    keys = ("ad_id", "scope_id", "report_id", "value_usd", "block_usd", "class", "fit", "count")
    return "{" + ", ".join(f"{k}={it[k]}" for k in keys if k in it) + "}"


TEST_SOURCES = ("test_prices", "test_result_date")


def test_source_ok(book: SourceBook, kind: str, item: dict[str, Any]) -> bool:
    """S16: test prices and the result date come from the request (question) or a limit reason's test-slot terms,
    never from the brief's decision deadline or testing allowance."""
    sid = str(item.get("source_id", ""))
    return kind not in TEST_SOURCES or sid == book.case.req.case_id or any(
        lim.limit_id == sid for rows in book.case.limits.values() for lim in rows)


def single(book: SourceBook, kind: str, item: Any, rejected: list[str]) -> dict[str, Any] | None:
    if not isinstance(item, dict):
        return None
    if not test_source_ok(book, kind, item):
        rejected.append(f"{kind}: must quote the question or a limit reason, not {item.get('source_id')}")
        return None
    kept = screen(book, kind, [item], rejected)
    return kept[0] if kept else None


def parse_constraints(raw: dict[str, Any] | None, book: SourceBook) -> tuple[Constraints, list[str], dict[str, Any]]:
    """Accepted constraints for the engine, rejection reasons, and the accepted raw items (for the trace).
    accepted["fit_downgraded"] lists fit=true items turned into fit=false by the clause rule (not a rejection)."""
    raw, rejected, downgraded = raw or {}, [], []
    acc = {k: screen(book, k, [x for x in raw.get(k) or [] if isinstance(x, dict)], rejected)
           for k in ("creative_fit", "per_ad_outcome_value", "measurement_class", "indivisible", "conditions")}
    acc["creative_fit"] = apply_clause_rule(book, acc["creative_fit"], downgraded)
    blocks_n = single(book, "max_blocks", raw.get("max_blocks"), rejected)
    prices = single(book, "test_prices", raw.get("test_prices"), rejected)
    if prices and not value_in_quote(float(prices.get("price_per_arm", -1)), prices["quote"]):
        rejected.append("test_prices: price_per_arm not in quote")
        prices = None
    timing = single(book, "test_result_date", raw.get("test_result_date"), rejected)
    c = Constraints(
        creative_fit={(i["ad_id"], i["scope_id"]): bool(i["fit"]) for i in acc["creative_fit"]},
        outcome_values={i["ad_id"]: float(i["value_usd"]) for i in acc["per_ad_outcome_value"]},
        measurement_class={i["report_id"]: i["class"] for i in acc["measurement_class"]},
        indivisible={(i["ad_id"], i["scope_id"]): float(i["block_usd"]) for i in acc["indivisible"]},
        max_blocks=int(blocks_n["count"]) if blocks_n else None,
        conditions=[str(i.get("text", "")) for i in acc["conditions"]],
        test_prices=TestPrices(float(prices["price_per_arm"]), int(prices.get("arms") or 2),
                               float(prices.get("one_time_fees") or 0.0)) if prices else None,
        test_timing=TestTiming(timing["start"], int(timing["delivery_days"]), int(timing["review_days"]),
                               timing["deadline"]) if timing else None,
    )
    return c, rejected, {**acc, "max_blocks": blocks_n, "test_prices": prices, "test_result_date": timing,
                         "fit_downgraded": downgraded}
