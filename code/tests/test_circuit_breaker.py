"""Circuit breaker and output gate (offline fakes; no API calls, temp cache and trace dirs)."""
from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace
from typing import Any, Callable

import anthropic
import httpx2
import pytest

import agent.llm as llm_mod
import main
from agent.llm import LLM, is_account_error


def api_error(cls: type, status: int, message: str) -> Exception:
    body = {"type": "error", "error": {"type": "invalid_request_error", "message": message}}
    resp = httpx2.Response(status, request=httpx2.Request("POST", "https://api.anthropic.com/v1/messages"), json=body)
    return cls(message, response=resp, body=body)


class FakeMessages:
    def __init__(self, behaviour: Callable[..., Any]) -> None:
        self.behaviour, self.calls = behaviour, 0

    def create(self, **kw: Any) -> Any:
        self.calls += 1
        return self.behaviour(**kw)


class TextOnly:
    """A model reply with no tool call: the loop ends in step_cap, an ordinary per-case fallback."""
    model = "claude-opus-5-5"

    def to_dict(self) -> dict[str, Any]:
        return {"content": [{"type": "text", "text": "I will look into it."}], "stop_reason": "end_turn",
                "usage": {"input_tokens": 5, "output_tokens": 3}, "model": self.model}


@pytest.fixture()
def fake_run(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> Callable[[Callable[..., Any]], tuple[int, Path, FakeMessages]]:
    monkeypatch.setattr(llm_mod, "CACHE_DIR", tmp_path / "llm")
    monkeypatch.setattr(main, "TRACE_DIR", tmp_path / "traces")
    monkeypatch.setattr(main, "api_key", lambda: "test-key")

    def run(behaviour: Callable[..., Any]) -> tuple[int, Path, FakeMessages]:
        fake = FakeMessages(behaviour)
        def make(key: str, usd: float) -> LLM:
            llm = LLM(key, budget_usd=usd)
            llm.client = SimpleNamespace(messages=fake, beta=SimpleNamespace(messages=fake))  # type: ignore[assignment]
            return llm
        monkeypatch.setattr(main, "make_llm", make)
        out = tmp_path / "output.csv"
        out.write_text("SENTINEL\n", encoding="utf-8")
        rc = main.main(["--cases", "samples", "--limit", "3", "--workers", "1", "--out", str(out)])
        return rc, out, fake
    return run


def test_billing_400_stops_the_run_and_leaves_output_untouched(fake_run: Callable) -> None:
    def broke(**kw: Any) -> Any:
        raise api_error(anthropic.BadRequestError, 400, "Your credit balance is too low to access the Anthropic API.")
    rc, out, fake = fake_run(broke)
    assert rc == 3 and out.read_text(encoding="utf-8") == "SENTINEL\n"
    assert fake.calls == 1  # breaker open: no further API calls for the remaining cases


def test_ordinary_per_case_fallback_still_writes(fake_run: Callable) -> None:
    rc, out, fake = fake_run(lambda **kw: TextOnly())
    text = out.read_text(encoding="utf-8")
    assert rc == 0 and text.startswith("case_id,allocations_json") and text.count("\n") == 4
    assert fake.calls == 3 * 8  # three cases, each to the step cap


def result(kind: str | None) -> Any:
    return SimpleNamespace(trace={"agent": {"fallback_kind": kind}})


def test_api_fallback_share_threshold() -> None:
    ok = [result("api")] * 2 + [result(None)] * 98
    assert main.output_gate(ok, None) is None
    bad = [result("api")] * 3 + [result(None)] * 97
    assert "3/100" in (main.output_gate(bad, None) or "")
    agent_only = [result("agent")] * 30 + [result(None)] * 70
    assert main.output_gate(agent_only, None) is None


def test_account_error_classification() -> None:
    assert is_account_error(api_error(anthropic.AuthenticationError, 401, "invalid x-api-key"))
    assert is_account_error(api_error(anthropic.PermissionDeniedError, 403, "not allowed"))
    assert is_account_error(api_error(anthropic.BadRequestError, 400, "You have reached your specified workspace API usage limits."))
    assert not is_account_error(api_error(anthropic.BadRequestError, 400, "messages.0.content: Field required"))
    assert not is_account_error(api_error(anthropic.RateLimitError, 429, "rate limited"))
