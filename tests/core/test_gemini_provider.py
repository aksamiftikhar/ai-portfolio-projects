from pydantic import BaseModel, Field, ValidationError

import asyncio
from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest

import packages.core.llm.gemini_provider as provider_module
from packages.core.config import AppSettings
from packages.core.llm import LLMProvider, LLMRequest, LLMResponse
from packages.core.llm.gemini_provider import GeminiProvider


class ExampleStructuredOutput(BaseModel):
    answer: str = Field(min_length=1, max_length=80)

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
        status="completed",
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
        llm_max_output_tokens=1024,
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
            "max_output_tokens": 1024,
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
        status="completed",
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
        status="completed",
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

def test_provider_sends_and_validates_response_schema() -> None:
    api_interaction = SimpleNamespace(
        output_text='{"answer":"Reliable AI systems"}',
        model="gemini-3.6-flash",
        usage=SimpleNamespace(
            total_input_tokens=10,
            total_output_tokens=6,
            total_tokens=16,
        ),
        id="interaction-structured",
        status="completed",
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

    async def run_case() -> LLMResponse:
        return await provider.generate(
            LLMRequest(
                input_text="Generate a structured answer.",
                response_schema=ExampleStructuredOutput,
            )
        )

    result = asyncio.run(run_case())

    create.assert_awaited_once_with(
        model="gemini-3.6-flash",
        input="Generate a structured answer.",
        generation_config={
            "max_output_tokens": 120,
        },
        store=False,
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": (
                ExampleStructuredOutput.model_json_schema()
            ),
        },
    )

    assert result.text == '{"answer":"Reliable AI systems"}'

def test_provider_rejects_invalid_structured_output() -> None:
    api_interaction = SimpleNamespace(
        output_text="{}",
        model="gemini-3.6-flash",
        usage=SimpleNamespace(
            total_input_tokens=10,
            total_output_tokens=2,
            total_tokens=12,
        ),
        id="interaction-invalid",
        status="completed",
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
        request_timeout_seconds=10,
    )

    provider = GeminiProvider(
        settings,
        client=mock_client,  # type: ignore[arg-type]
    )

    async def run_case() -> LLMResponse:
        return await provider.generate(
            LLMRequest(
                input_text="Generate a structured answer.",
                response_schema=ExampleStructuredOutput,
            )
        )

    with pytest.raises(ValidationError):
        asyncio.run(run_case())

def test_provider_rejects_incomplete_interaction() -> None:
    api_interaction = SimpleNamespace(
        status="incomplete",
        output_text=(
            "Here is the JSON requested:\n```json"
        ),
        model="gemini-3.6-flash",
        usage=SimpleNamespace(
            total_input_tokens=59,
            total_output_tokens=9,
            total_thought_tokens=287,
            total_tokens=355,
        ),
        id="interaction-incomplete",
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
        llm_max_output_tokens=1024,
        request_timeout_seconds=10,
    )

    provider = GeminiProvider(
        settings,
        client=mock_client,  # type: ignore[arg-type]
    )

    async def run_case() -> LLMResponse:
        return await provider.generate(
            LLMRequest(
                input_text="Generate structured output.",
            )
        )

    with pytest.raises(
        RuntimeError,
        match=(
            "Gemini interaction did not complete "
            r"\(status='incomplete', "
            r"output_tokens=9, thought_tokens=287\)"
        ),
    ):
        asyncio.run(run_case())