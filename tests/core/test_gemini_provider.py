import asyncio
from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest

import packages.core.llm.gemini_provider as provider_module
from packages.core.config import AppSettings
from packages.core.llm import LLMProvider, LLMRequest
from packages.core.llm.gemini_provider import GeminiProvider


def test_provider_requires_key_without_injected_client() -> None:
    settings = AppSettings(
        _env_file=None,
        gemini_api_key=None,
    )

    with pytest.raises(
        ValueError,
        match="APP_GEMINI_API_KEY is required",
    ):
        GeminiProvider(settings)


def test_provider_sends_request_and_maps_interaction(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    times = iter((20.0, 20.4))

    monkeypatch.setattr(
        provider_module,
        "perf_counter",
        lambda: next(times),
    )

    api_interaction = SimpleNamespace(
        output_text="Reliable document intelligence",
        model="gemini-3.6-flash",
        usage=SimpleNamespace(
            total_input_tokens=16,
            total_output_tokens=5,
            total_tokens=21,
        ),
        id="interaction-123",
    )

    create = AsyncMock(return_value=api_interaction)

    mock_client = SimpleNamespace(
        aio=SimpleNamespace(
            interactions=SimpleNamespace(
                create=create,
            )
        )
    )

    settings = AppSettings(
        _env_file=None,
        llm_provider="gemini",
        llm_model="gemini-3.6-flash",
        llm_max_output_tokens=120,
        request_timeout_seconds=10,
    )

    provider = GeminiProvider(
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
        model="gemini-3.6-flash",
        input="Write a product headline.",
        generation_config={
            "max_output_tokens": 120,
        },
        store=False,
        system_instruction="Use fewer than ten words.",
    )

    assert result.text == "Reliable document intelligence"
    assert result.provider == "gemini"
    assert result.model == "gemini-3.6-flash"
    assert result.usage.input_tokens == 16
    assert result.usage.output_tokens == 5
    assert result.usage.total_tokens == 21
    assert result.latency_seconds == pytest.approx(0.4)
    assert result.request_id == "interaction-123"


def test_provider_rejects_interaction_without_usage() -> None:
    api_interaction = SimpleNamespace(
        output_text="Generated text",
        usage=None,
    )

    create = AsyncMock(return_value=api_interaction)

    mock_client = SimpleNamespace(
        aio=SimpleNamespace(
            interactions=SimpleNamespace(
                create=create,
            )
        )
    )

    provider = GeminiProvider(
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


def test_gemini_provider_satisfies_provider_protocol() -> None:
    mock_client = SimpleNamespace(
        aio=SimpleNamespace(
            interactions=SimpleNamespace(
                create=AsyncMock(),
            )
        )
    )

    provider = GeminiProvider(
        AppSettings(_env_file=None),
        client=mock_client,  # type: ignore[arg-type]
    )

    assert isinstance(provider, LLMProvider)
    
def test_provider_rejects_interaction_without_text() -> None:
    api_interaction = SimpleNamespace(
        output_text=None,
        usage=SimpleNamespace(
            total_input_tokens=5,
            total_output_tokens=0,
            total_tokens=5,
        ),
    )

    create = AsyncMock(return_value=api_interaction)

    mock_client = SimpleNamespace(
        aio=SimpleNamespace(
            interactions=SimpleNamespace(
                create=create,
            )
        )
    )

    provider = GeminiProvider(
        AppSettings(_env_file=None),
        client=mock_client,  # type: ignore[arg-type]
    )

    async def run_case():
        return await provider.generate(
            LLMRequest(input_text="Generate a title.")
        )

    with pytest.raises(
        RuntimeError,
        match="did not include text output",
    ):
        asyncio.run(run_case())