"""Run configuration. Every value can be overridden by an environment variable; model names live here,
never in prompts.

MEDIA_MODEL describes each image/video once (cached): a misread creative can make an ad look like it fits
a placement and release money without real evidence, so the strongest model reads media.
AGENT_MODEL runs the per-case loop; chosen by the sample comparison (LABEL_CONVENTIONS "Agent model"):
Haiku p3.4 (repairs 22, 1 fallback), Sonnet p3.4 (row-exact 17, recall .959) and Haiku p3.5 (row-exact 19) failed the
match-Opus rule, so Opus. Final prompt p3.9d on the samples: row-exact 30/37, plan-exact 37/37 (code/evaluation/sample_metrics.md);
scored run cost in code/evaluation/usage_report.md.
"""
from __future__ import annotations

import os

MEDIA_MODEL: str = os.environ.get("ORCH_MEDIA_MODEL", "claude-opus-5-5")
AGENT_MODEL: str = os.environ.get("ORCH_AGENT_MODEL", "claude-opus-5-5")
# Evaluator judge: a different, cheaper model than the agent, so the agent is never graded by itself.
JUDGE_MODEL: str = os.environ.get("ORCH_JUDGE_MODEL", "claude-haiku-5-5")
EFFORT: str = os.environ.get("ORCH_EFFORT", "medium")
MAX_RUN_USD: float = float(os.environ.get("ORCH_MAX_USD", "150"))
API_FALLBACK_MAX_SHARE: float = float(os.environ.get("ORCH_API_FALLBACK_MAX_SHARE", "0.02"))

# USD per million tokens. Given: Opus $4/$20, cache read $0.20, cache write $5; Sonnet $2/$10, cache read $0.10;
# Haiku $0.10/$0.50 for prompts under 100K tokens ($0.50/$2.50 beyond). Assumed (not given): cache write = 1.25x input
# for Sonnet and Haiku, Haiku cache read = 0.1x input.
PRICES: dict[str, dict[str, float]] = {
    "claude-opus-5-5": {"input": 4.0, "output": 20.0, "cache_read": 0.20, "cache_write": 5.0},
    "claude-sonnet-5-5": {"input": 2.0, "output": 10.0, "cache_read": 0.10, "cache_write": 2.50},
    "claude-haiku-5-5": {"input": 0.10, "output": 0.50, "cache_read": 0.01, "cache_write": 0.125,
                         "long_threshold": 100_000, "long_input": 0.50, "long_output": 2.50},
}
# Models that take the server-side refusal fallback (fallbacks="default"); Haiku has none.
FALLBACK_MODELS: frozenset[str] = frozenset({"claude-opus-5-5", "claude-sonnet-5-5"})


def call_cost(model: str, usage: dict[str, int]) -> float:
    """USD for one response's usage, with long-prompt pricing where the model has it."""
    p = PRICES.get(model, PRICES["claude-opus-5-5"])
    inp, read, write = (usage.get(k) or 0 for k in ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"))
    out = usage.get("output_tokens") or 0
    long_ = "long_threshold" in p and inp + read + write > p["long_threshold"]
    scale = p["long_input"] / p["input"] if long_ else 1.0
    out_rate = p["long_output"] if long_ else p["output"]
    return (inp * p["input"] * scale + read * p["cache_read"] * scale + write * p["cache_write"] * scale
            + out * out_rate) / 1e6
