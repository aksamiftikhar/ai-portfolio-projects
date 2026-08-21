import asyncio

from packages.core.llm import (
    LLMProvider,
    LLMRequest,
    LLMResponse,
    TokenUsage,
)


class FakeLLMProvider:
    async def generate(
        self,
        request: LLMRequest,
    ) -> LLMResponse:
        return LLMResponse(
            text=f"Generated: {request.input_text}",
            provider="fake",
            model="fake-model",
            usage=TokenUsage(
                input_tokens=5,
                output_tokens=3,
                total_tokens=8,
            ),
            latency_seconds=0.01,
            request_id="fake-response-1",
        )


def test_structural_provider_implements_protocol() -> None:
    provider = FakeLLMProvider()

    assert isinstance(provider, LLMProvider)


def test_application_can_use_provider_contract() -> None:
    async def run_case() -> LLMResponse:
        provider: LLMProvider = FakeLLMProvider()

        return await provider.generate(
            LLMRequest(input_text="Write a headline"),
        )

    response = asyncio.run(run_case())

    assert response.text == "Generated: Write a headline"
    assert response.provider == "fake"
    assert response.usage.total_tokens == 8