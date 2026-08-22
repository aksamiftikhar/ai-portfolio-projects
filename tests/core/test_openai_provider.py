import asyncio
from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest
from openai import AsyncOpenAI

import packages.core.llm.openai_provider as provider_module
from packages.core.config import AppSettings
from packages.core.llm import LLMProvider, LLMRequest
from packages.core.llm.openai_provider import OpenAIProvider


def test_provider_requires_key_without_injected_client() -> None:
    settings = AppSettings(
        _env_file=None,
        openai_api_key=None,
    )

    with pytest.raises(
        ValueError,
        match="APP_OPENAI_API_KEY is required",
    ):
        OpenAIProvider(settings)


def test_provider_sends_request_and_maps_response(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    times = iter((10.0, 10.25))
    monkeypatch.setattr(
        provider_module,
        "perf_counter",
        lambda: next(times),
    )

    api_response = SimpleNamespace(
        output_text="A concise generated headline",
        model="resolved-test-model",
        usage=SimpleNamespace(
            input_tokens=14,
            output_tokens=6,
            total_tokens=20,
        ),
        _request_id="request-123",
    )

    create = AsyncMock(return_value=api_response)
    mock_client = SimpleNamespace(
        responses=SimpleNamespace(create=create),
    )

    settings = AppSettings(
        _env_file=None,
        llm_model="requested-test-model",
        llm_max_output_tokens=120,
    )

    provider = OpenAIProvider(
        settings,
        client=mock_client,  # type: ignore[arg-type]
    )

    async def run_case():
        return await provider.generate(
            LLMRequest(
                input_text="Write a product headline.",
                instructions="Use fewer than ten words.",
            )
        )

    result = asyncio.run(run_case())

    create.assert_awaited_once_with(
        model="requested-test-model",
        input="Write a product headline.",
        max_output_tokens=120,
        instructions="Use fewer than ten words.",
    )

    assert result.text == "A concise generated headline"
    assert result.provider == "openai"
    assert result.model == "resolved-test-model"
    assert result.usage.input_tokens == 14
    assert result.usage.output_tokens == 6
    assert result.usage.total_tokens == 20
    assert result.latency_seconds == 0.25
    assert result.request_id == "request-123"


def test_openai_provider_satisfies_provider_protocol() -> None:
    mock_client = SimpleNamespace(
        responses=SimpleNamespace(create=AsyncMock()),
    )

    provider = OpenAIProvider(
        AppSettings(_env_file=None),
        client=mock_client,  # type: ignore[arg-type]
    )

    assert isinstance(provider, LLMProvider)
def test_provider_omits_absent_instructions() -> None:
    api_response = SimpleNamespace(
        output_text="Generated text",
        model="resolved-test-model",
        usage=SimpleNamespace(
            input_tokens=5,
            output_tokens=3,
            total_tokens=8,
        ),
        _request_id=None,
    )

    create = AsyncMock(return_value=api_response)
    mock_client = SimpleNamespace(
        responses=SimpleNamespace(create=create),
    )

    settings = AppSettings(
        _env_file=None,
        llm_model="requested-test-model",
        llm_max_output_tokens=80,
    )

    provider = OpenAIProvider(
        settings,
        client=mock_client,  # type: ignore[arg-type]
    )

    async def run_case():
        return await provider.generate(
            LLMRequest(input_text="Generate a title.")
        )

    asyncio.run(run_case())

    create.assert_awaited_once_with(
        model="requested-test-model",
        input="Generate a title.",
        max_output_tokens=80,
    )


def test_provider_rejects_response_without_usage() -> None:
    api_response = SimpleNamespace(
        usage=None,
    )

    create = AsyncMock(return_value=api_response)
    mock_client = SimpleNamespace(
        responses=SimpleNamespace(create=create),
    )

    provider = OpenAIProvider(
        AppSettings(_env_file=None),
        client=mock_client,  # type: ignore[arg-type]
    )

    async def run_case():
        return await provider.generate(
            LLMRequest(input_text="Generate a title.")
        )

    with pytest.raises(
        RuntimeError,
        match="did not include token usage",
    ):
        asyncio.run(run_case())