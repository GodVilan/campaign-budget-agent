"""Analyzed comparisons and test arithmetic (S16, S20).

S16: an analyzed entry is written for every completed test whose arms touch the case's pairs and
whose arm rows are all reported on/before as_of. Per-arm numbers are pooled exactly like metric rows.
S20: language is credited only if the arms' copy languages differ and each matches its audience's
language setting; otherwise the test compares full ads.
"""
from __future__ import annotations

import math
import unicodedata
from collections import Counter
from datetime import date, timedelta

from engine.case import CaseFacts, Pair
from engine.evidence import CONFIRMED, pool_pair
from engine.metrics import primary_value, secondary_block
from loaders import AbTestArm
from schema import Comparison

# Script -> languages that can be written in it. Domain reason: the script bounds the possible languages;
# Latin-script languages cannot be told apart without reading, so S20 fails closed for them.
SCRIPT_LANGS: dict[str, set[str]] = {
    "TELUGU": {"te"}, "DEVANAGARI": {"hi", "mr", "ne"}, "TAMIL": {"ta"}, "BENGALI": {"bn", "as"},
    "GUJARATI": {"gu"}, "KANNADA": {"kn"}, "MALAYALAM": {"ml"}, "GURMUKHI": {"pa"}, "HANGUL": {"ko"},
    "HIRAGANA": {"ja"}, "KATAKANA": {"ja"}, "CJK": {"zh", "ja"}, "THAI": {"th"}, "ARABIC": {"ar", "ur", "fa"},
    "CYRILLIC": {"ru", "uk", "bg"}, "GREEK": {"el"}, "HEBREW": {"he"},
    "LATIN": {"en", "es", "fr", "de", "pt", "it", "nl", "sv", "cy", "vi", "id", "tr", "pl"},
}


def script_languages(text: str | None) -> set[str]:
    """Languages consistent with the dominant script of the copy (empty set when unknown)."""
    scripts: Counter = Counter()
    for ch in text or "":
        if ch.isalpha():
            name = unicodedata.name(ch, "")
            scripts.update(k for k in SCRIPT_LANGS if name.startswith(k))
    return set(SCRIPT_LANGS[scripts.most_common(1)[0][0]]) if scripts else set()


def language_credit(copy_langs: list[set[str]], audience_langs: list[str | None]) -> bool:
    """S20: credit language only if arms' copy languages differ and each matches its audience."""
    if len(copy_langs) < 2 or any(not c for c in copy_langs):
        return False
    differ = all(a.isdisjoint(b) for i, a in enumerate(copy_langs) for b in copy_langs[i + 1:])
    match = all(aud is not None and aud.split("-")[0] in c for c, aud in zip(copy_langs, audience_langs))
    return differ and match


def visible_tests(case: CaseFacts) -> list[str]:
    """S16: completed tests on the case's pairs, every arm row reported on/before as_of."""
    return sorted(cid for cid, rows in case.tests.items()
                  if max(r.reported_on for r in rows) <= case.req.as_of)


def arm_pair(case: CaseFacts, rows: list[AbTestArm]) -> Pair:
    dels = tuple(case.deliveries[r.delivery_id] for r in rows)
    return Pair(dels[0].ad_id, dels[0].scope_id, dels)


def arm_summary(case: CaseFacts, arm_id: str, rows: list[AbTestArm]) -> tuple[str, bool | None, bool]:
    """One arm's pooled result as text, whether it meets the limit, and whether anything is pending."""
    pair = arm_pair(case, rows)
    ev = pool_pair(pair, case.outcomes, case.secondaries, case.req.as_of)
    value, status = primary_value(case.req, ev, case.req.outcome_value_usd)
    sec = secondary_block(case.req, ev)
    prim = f"{case.req.objective} {value:g}" if value is not None else f"{case.req.objective} {status}"
    secd = f"{sec.name} {sec.value:g}%" if sec.value is not None else f"{sec.name} {sec.status}"
    text = (f"{arm_id} ({pair.ad_id}, {', '.join(d.delivery_id for d in pair.deliveries)}): {prim} "
            f"from ${ev.spend:g} and {ev.outcomes if ev.outcomes is not None else 'pending'} outcomes; {secd}")
    pending = status != CONFIRMED or sec.status != CONFIRMED
    return text, sec.meets_limit, pending


def analyzed_entry(case: CaseFacts, comparison_id: str) -> Comparison:
    rows = case.tests[comparison_id]
    arms = sorted({r.arm_id for r in rows})
    by_arm = {a: [r for r in rows if r.arm_id == a] for a in arms}
    summaries = {a: arm_summary(case, a, by_arm[a]) for a in arms}
    meeting = [a for a in arms if summaries[a][1] is True]
    pending = [a for a in arms if summaries[a][2]]
    copies = [script_languages(case.ads[arm_pair(case, by_arm[a]).ad_id].ad_copy) for a in arms]
    audiences = [case.scope_by_id.get(arm_pair(case, by_arm[a]).scope_id) for a in arms]
    credit = language_credit(copies, [s.language if s else None for s in audiences])
    lang_test = all(copies) and any(a.isdisjoint(b) for i, a in enumerate(copies) for b in copies[i + 1:])
    varied = ["copy language"] if credit else (
        ["full ad (copy language differs but does not match each audience; language not credited)"]
        if lang_test else [by_arm[arms[-1]][0].changed_element])
    finding = (". ".join(summaries[a][0] for a in arms) + f". Meets the {case.req.secondary_operator} "
               f"{case.req.secondary_limit_pct:g}% limit: {', '.join(meeting) or 'none'}. "
               f"Pending: {', '.join(pending) or 'none'}.")
    return Comparison(status="analyzed", comparison_id=comparison_id, arms=arms, varied=varied,
                      held_fixed=[by_arm[arms[0]][0].held_fixed], finding=finding)


def analyzed_comparisons(case: CaseFacts) -> list[Comparison]:
    return [analyzed_entry(case, cid) for cid in visible_tests(case)]


# --- S16 test arithmetic (used by P3 proposals; exact and deterministic) ---

def estimated_cost_usd(price_per_arm: float, arms: int = 2, one_time_fees: float = 0.0) -> float:
    return round(price_per_arm * arms + one_time_fees, 2)


def available_for_test_usd(unallocated_usd: float) -> float:
    """S16: the test budget is what the rollout leaves unallocated."""
    return round(unallocated_usd, 2)


def fits_budget(estimated: float, available: float) -> bool:
    return estimated <= available + 0.005


def delivery_days(required_per_arm: int, per_arm_per_day: int) -> int:
    return math.ceil(required_per_arm / per_arm_per_day)


def result_date(start: str, delivery: int, review: int) -> str:
    """Start date is day zero; add full delivery days, then full review days."""
    return (date.fromisoformat(start) + timedelta(days=delivery + review)).isoformat()


def fits_deadline(start: str, delivery: int, review: int, deadline: str) -> bool:
    return result_date(start, delivery, review) <= deadline
