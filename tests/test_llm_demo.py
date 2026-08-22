import asyncio

import pytest

import scripts.llm_demo as demo_module
from packages.core.config import AppSettings
from packages.core.llm import (
    LLMRequest,
    LLMResponse,
    TokenUsage,
)


class FakeLLMProvider:
    received_request: LLMRequest | None = None

    async def generate(
        self,
        request: LLMRequest,
    ) -> LLMResponse:
        type(self).received_request = request

        return LLMResponse(
            text="Reliable AI for document intelligence",
            provider="gemini",
            model="gemini-test-model",
            usage=TokenUsage(
                input_tokens=12,
                output_tokens=6,
                total_tokens=18,
            ),
            latency_seconds=0.375,
            request_id="interaction-demo-123",
        )


def test_demo_prints_generated_text_and_metrics(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    settings = AppSettings(_env_file=None)
    fake_provider = FakeLLMProvider()

    monkeypatch.setattr(
        demo_module,
        "AppSettings",
        lambda: settings,
    )
    monkeypatch.setattr(
        demo_module,
        "create_llm_provider",
        lambda supplied_settings: fake_provider,
    )

    asyncio.run(demo_module.run_demo())

    captured = capsys.readouterr()

    assert (
        "Reliable AI for document intelligence"
        in captured.out
    )
    assert "Provider: gemini" in captured.out
    assert "Model: gemini-test-model" in captured.out
    assert "Latency: 0.375 seconds" in captured.out
    assert "Input tokens: 12" in captured.out
    assert "Output tokens: 6" in captured.out
    assert "Total tokens: 18" in captured.out
    assert "Request ID: interaction-demo-123" in captured.out

    request = FakeLLMProvider.received_request

    assert request is not None
    assert "document intelligence" in request.input_text
    assert request.instructions is not None