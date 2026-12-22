"""Unit tests for the modern llm_gateway fallback path when _legacy is absent."""

from __future__ import annotations

import sys
from types import SimpleNamespace
from unittest import mock

import pytest


@pytest.fixture
def modern_only(monkeypatch: pytest.MonkeyPatch) -> None:
    for name in (
        "llm_gateway._legacy",
        "llm_gateway._legacy.detection",
        "llm_gateway._legacy.provider",
        "llm_gateway._legacy.audit",
        "llm_gateway._legacy.registry_data_loader",
        "llm_gateway.registry_data_loader",
    ):
        monkeypatch.setitem(sys.modules, name, None)
    monkeypatch.delenv("RUNTIME_LLM_BUDGET_USD", raising=False)


def test_resolve_llm_modern_detection_fallback(modern_only: None) -> None:
    prov = SimpleNamespace(provider_name="local-omlx")
    with mock.patch("llm_gateway.detection.detect_backends", return_value=[prov]):
        from runtime.executor.engine import _resolve_llm_provider_and_model

        provider, _model, info = _resolve_llm_provider_and_model("qwen3", tools=None)
    assert provider is prov
    assert info["selection_mode"] == "modern_detection"


def test_call_llm_modern_fallback_records_cost(modern_only: None) -> None:
    import llm_gateway.budget as budget_mod
    import llm_gateway.provider as provider_mod

    class FakeProvider:
        provider_name = "local-omlx"
        default_model = "qwen3"

        async def generate(self, request: object) -> SimpleNamespace:
            return SimpleNamespace(
                content="ok",
                model="qwen3",
                provider="local-omlx",
                finish_reason="stop",
                tool_calls=[],
                usage={"prompt_tokens": 12, "completion_tokens": 5},
            )

    costs: list[tuple] = []
    with (
        mock.patch("llm_gateway.detection.detect_backends", return_value=[FakeProvider()]),
        mock.patch.object(provider_mod, "record_llm_cost", lambda m, i, o: costs.append((m, i, o))),
        mock.patch.object(budget_mod, "estimate_cost", return_value=0.0005),
    ):
        from runtime.executor.engine import AgentRuntime

        rt = AgentRuntime.__new__(AgentRuntime)
        rt.model = "qwen3"
        result = rt._call_llm([{"role": "user", "content": "hi"}], request_context={"task_id": "t-modern"})

    assert result["content"] == "ok"
    assert costs == [("qwen3", 12, 5)]
