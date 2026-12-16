"""Rationale v0, written from the case's decision record only (funded, rejected, unallocated)."""
from __future__ import annotations

from engine.case import CaseFacts, PairKey
from engine.evidence import PairEvidence
from engine.planner import Decision
from engine.refs import money, place
from schema import DecisionMetric


def primary_text(objective: str, row: DecisionMetric, ev: PairEvidence) -> str:
    v = row.primary.value
    if v is None:
        return f"{objective} {row.primary.status}"
    if objective == "cost_per_outcome":
        return f"${v:.2f} per outcome"
    if objective == "net_value":
        per = f", ${v / ev.spend:.2f} per $ of spend" if ev.spend else ""
        return f"net ${v:,.2f}{per}"
    return f"{v:g} outcomes" + (f" ({v / ev.spend:.3f} per $)" if ev.spend else "")


def secondary_text(row: DecisionMetric) -> str:
    s = row.secondary
    return f"{s.name} {s.value:g}%" if s.value is not None else f"{s.name} {s.status}"


def funded_sentences(case: CaseFacts, decision: Decision, rows: dict[PairKey, DecisionMetric],
                     evidence: dict[PairKey, PairEvidence]) -> list[str]:
    out = []
    for f in decision.funded:
        row, ev = rows[f.key], evidence[f.key]
        out.append(f"Fund {f.key[0]} in {place(case, f.key[1])} with {money(f.amount)}: "
                   f"{primary_text(case.req.objective, row, ev)}, {secondary_text(row)} "
                   f"({row.secondary.operator} {row.secondary.limit:g}%); {f.binding.replace('_', ' ')} binds.")
    return out


def build_rationale(case: CaseFacts, decision: Decision, rows: dict[PairKey, DecisionMetric],
                    evidence: dict[PairKey, PairEvidence]) -> str:
    parts = funded_sentences(case, decision, rows, evidence)
    if decision.rejected:
        parts.append("Not funded: " + "; ".join(f"{k[0]} in {place(case, k[1])} ({why})"
                                                 for k, why in decision.rejected) + ".")
    if case.ineligible_pairs:
        parts.append(f"{len(case.ineligible_pairs)} delivered pairs in ineligible scopes are excluded.")
    for keys in decision.ties:
        parts.append("Tie on objective per dollar between " + ", ".join(f"{a} in {place(case, s)}" for a, s in keys)
                     + "; broken by more outcomes, then lower spend.")
    parts.append(f"{money(decision.unallocated)} of {money(decision.budget)} stays unallocated: "
                 f"{decision.unallocated_reason}.")
    return " ".join(parts)
