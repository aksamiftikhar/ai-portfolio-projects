import asyncio
from types import SimpleNamespace

import pytest
from pydantic import ValidationError
from unittest.mock import AsyncMock

from packages.core.llm.contracts import (
    LLMRequest,
    LLMResponse,
    TokenUsage,
)
from packages.modules.content_generation import (
    CONTENT_OUTLINE_PROMPT,
    ContentGenerationService,
    ContentOutline,
)


def make_response(text: str) -> LLMResponse:
    return LLMResponse(
        text=text,
        provider="test",
        model="test-model",
        usage=TokenUsage(
            input_tokens=20,
            output_tokens=30,
            total_tokens=50,
        ),
        latency_seconds=0.1,
        request_id="test-request",
    )


def test_service_returns_typed_content_outline() -> None:
    provider = SimpleNamespace(
        generate=AsyncMock(
            return_value=make_response(
                (
                    '{"title":"Reliable AI Systems",'
                    '"summary":"A practical introduction.",'
                    '"key_points":['
                    '"Validate model output.",'
                    '"Measure reliability.",'
                    '"Keep providers replaceable."'
                    "]}"
                )
            )
        )
    )

    service = ContentGenerationService(
        provider=provider,  # type: ignore[arg-type]
    )

    async def run_case() -> ContentOutline:
        return await service.generate_outline(
            topic="Reliable AI",
            audience="Software developers",
            purpose="Explain production practices",
        )

    outline = asyncio.run(run_case())

    assert isinstance(outline, ContentOutline)
    assert outline.title == "Reliable AI Systems"
    assert len(outline.key_points) == 3

    expected_input = CONTENT_OUTLINE_PROMPT.render(
        topic="Reliable AI",
        audience="Software developers",
        purpose="Explain production practices",
    )

    provider.generate.assert_awaited_once_with(
        LLMRequest(
            input_text=expected_input,
            instructions=(
                CONTENT_OUTLINE_PROMPT.instructions
            ),
            response_schema=ContentOutline,
        )
    )


def test_service_rejects_invalid_provider_output() -> None:
    provider = SimpleNamespace(
        generate=AsyncMock(
            return_value=make_response(
                '{"title":"Incomplete outline"}'
            )
        )
    )

    service = ContentGenerationService(
        provider=provider,  # type: ignore[arg-type]
    )

    async def run_case() -> ContentOutline:
        return await service.generate_outline(
            topic="Reliable AI",
            audience="Software developers",
            purpose="Explain production practices",
        )

    with pytest.raises(ValidationError):
        asyncio.run(run_case())


def test_service_rejects_blank_input_before_provider_call() -> None:
    provider = SimpleNamespace(
        generate=AsyncMock()
    )

    service = ContentGenerationService(
        provider=provider,  # type: ignore[arg-type]
    )

    async def run_case() -> ContentOutline:
        return await service.generate_outline(
            topic="   ",
            audience="Software developers",
            purpose="Explain production practices",
        )

    with pytest.raises(
        ValueError,
        match="'topic' must be a nonblank string",
    ):
        asyncio.run(run_case())

    provider.generate.assert_not_awaited()