"""Claude client wrapper: backoff with jitter, prompt caching, per-call pricing, replay cache, circuit breaker.

Smoke-test facts (claude-opus-5-5, anthropic 2.20.0, 2026-12-12; scratch/smoke.py):
- forced tool_choice ("tool"/"any") -> 400 "not supported for this model": use auto + prompt steering;
- temperature -> 400 "Extra inputs are not permitted" (the SDK rejects the kwarg too): not sent;
- client.beta.messages.create accepts fallbacks="default" (beta server-side-fallback-2026-07-01),
  output_config.effort and cache_control together; a 2.6k-token system prefix was read from cache on call 2.
Circuit breaker: an account-level failure (credit, spend or usage limit, billing, auth, permission) opens the
breaker; every later request raises AccountError without calling the API, and main.py exits without writing.
The key comes from ANTHROPIC_API_KEY, else the repo-root .env; it is never logged.
"""
from __future__ import annotations

import hashlib
import json
import os
import random
import threading
import time
from collections import defaultdict
from dataclasses import dataclass, field
from typing import Any

import anthropic

from agent.prompts import PROMPT_VERSION
from config import AGENT_MODEL, EFFORT, FALLBACK_MODELS, call_cost
from loaders import REPO_ROOT

MAX_TOKENS = 16000
CACHE_DIR = REPO_ROOT / ".cache" / "llm"
FALLBACK_BETA = "server-side-fallback-2026-07-01"
RETRYABLE = (anthropic.RateLimitError, anthropic.InternalServerError, anthropic.APITimeoutError,
             anthropic.APIConnectionError)
# Typed account-level errors (codes subclass their status class, so they are checked before RETRYABLE).
ACCOUNT_CLASSES = (anthropic.AuthenticationError, anthropic.PermissionDeniedError, anthropic.EnforcedSpendLimitReachedError,
                   anthropic.ContractSpendLimitReachedError, anthropic.LinkedBillingRequiredError,
                   anthropic.LinkedOrganizationBillingUnavailableError, anthropic.LinkedOrganizationSpendLimitReachedError)
# Last resort for a 400 with no error code: the two account failures observed on 2026-12-12 came back as plain
# invalid_request_error ("credit balance is too low", "workspace API usage limits"); type/status cannot tell them
# from a malformed request, so these markers are matched on the 400 body only.
ACCOUNT_400_MARKERS = ("credit balance", "usage limit", "spend limit", "billing")


class BudgetExceeded(RuntimeError):
    """The run-level USD cap is reached; remaining cases fall back to the engine plan."""


class AccountError(RuntimeError):
    """The API account itself failed; the run must stop and leave output.csv untouched."""


def is_account_error(e: Exception) -> bool:
    if isinstance(e, ACCOUNT_CLASSES):
        return True
    if isinstance(e, anthropic.APIStatusError) and e.status_code == 402:
        return True
    if isinstance(e, anthropic.BadRequestError) and not getattr(e, "error_code", None):
        return any(m in str(e.message).lower() for m in ACCOUNT_400_MARKERS)
    return False


def api_key() -> str | None:
    key = os.environ.get("ANTHROPIC_API_KEY")
    env = REPO_ROOT / ".env"
    if not key and env.exists():
        for line in env.read_text(encoding="utf-8").splitlines():
            if line.startswith("ANTHROPIC_API_KEY="):
                key = line.split("=", 1)[1].strip().strip('"').strip("'")
    return key or None


@dataclass
class Usage:
    calls: int = 0
    replayed: int = 0
    input_tokens: int = 0
    output_tokens: int = 0
    cache_read: int = 0
    cache_write: int = 0
    usd: float = 0.0

    def add(self, u: dict[str, Any], model: str) -> None:
        self.calls += 1
        self.input_tokens += u.get("input_tokens") or 0
        self.output_tokens += u.get("output_tokens") or 0
        self.cache_read += u.get("cache_read_input_tokens") or 0
        self.cache_write += u.get("cache_creation_input_tokens") or 0
        self.usd += call_cost(model, u)

    def as_dict(self) -> dict[str, Any]:
        return {**self.__dict__, "usd": round(self.usd, 4)}


@dataclass
class LLM:
    key: str
    model: str = AGENT_MODEL
    max_attempts: int = 6
    budget_usd: float | None = None
    breaker: str | None = None
    usage: dict[str, Usage] = field(default_factory=lambda: defaultdict(Usage))
    lock: threading.Lock = field(default_factory=threading.Lock)

    def __post_init__(self) -> None:
        self.client = anthropic.Anthropic(api_key=self.key, max_retries=0, timeout=300.0)
        CACHE_DIR.mkdir(parents=True, exist_ok=True)

    def request(self, system: str, tools: list[dict[str, Any]], messages: list[dict[str, Any]],
                max_tokens: int = MAX_TOKENS, model: str | None = None) -> dict[str, Any]:
        params: dict[str, Any] = {
            "model": model or self.model, "max_tokens": max_tokens, "messages": messages,
            "system": [{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}],
            "output_config": {"effort": EFFORT}, "cache_control": {"type": "ephemeral"},
        }
        if tools:
            params["tools"] = tools[:-1] + [{**tools[-1], "cache_control": {"type": "ephemeral"}}]
        return self.cached_call(params)

    def cached_call(self, params: dict[str, Any]) -> dict[str, Any]:
        """Replay cache keyed on sha256(request + PROMPT_VERSION + model); stored outside code/."""
        if self.breaker:
            raise AccountError(f"circuit breaker open: {self.breaker}")
        digest = hashlib.sha256((json.dumps(params, sort_keys=True, default=str) + PROMPT_VERSION
                                 + params["model"]).encode("utf-8")).hexdigest()
        path = CACHE_DIR / f"{digest}.json"
        if not path.exists() and self.budget_usd is not None and self.total_usd() >= self.budget_usd:
            raise BudgetExceeded(f"run cap ${self.budget_usd:g} reached (spent ${self.total_usd():.2f})")
        if path.exists():
            data = json.loads(path.read_text(encoding="utf-8"))
            with self.lock:
                self.usage[params["model"]].replayed += 1
            return {**data, "replayed": True}
        data = self.call_with_backoff(params)
        path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        return {**data, "replayed": False}

    def send(self, params: dict[str, Any]) -> Any:
        if params["model"] in FALLBACK_MODELS:
            return self.client.beta.messages.create(betas=[FALLBACK_BETA], fallbacks="default", **params)
        return self.client.messages.create(**params)

    def call_with_backoff(self, params: dict[str, Any]) -> dict[str, Any]:
        """Account errors open the breaker; 429 / 5xx / 529 / timeouts back off with full jitter."""
        for attempt in range(self.max_attempts):
            try:
                msg = self.send(params)
                data = msg.to_dict()
                with self.lock:
                    self.usage[msg.model or params["model"]].add(data.get("usage") or {}, msg.model or params["model"])
                return data
            except Exception as e:
                if is_account_error(e):
                    with self.lock:
                        self.breaker = self.breaker or f"{type(e).__name__}: {str(e)[:160]}"
                    raise AccountError(self.breaker) from e
                if not isinstance(e, RETRYABLE) or attempt == self.max_attempts - 1:
                    raise
                retry_after = getattr(getattr(e, "response", None), "headers", {}).get("retry-after")
                time.sleep(float(retry_after) if retry_after else random.uniform(0, min(60.0, 2.0 * 2 ** attempt)))
        raise RuntimeError("unreachable")

    def total_usd(self) -> float:
        with self.lock:
            return sum(u.usd for u in self.usage.values())

    def totals(self) -> dict[str, dict[str, Any]]:
        return {m: u.as_dict() for m, u in self.usage.items()}
