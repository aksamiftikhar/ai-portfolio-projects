from time import perf_counter
from typing import Any

from openai import AsyncOpenAI

from packages.core.config import AppSettings
from packages.core.llm.contracts import (
    LLMRequest,
    LLMResponse,
    TokenUsage,
)


class OpenAIProvider:
    """OpenAI Responses API implementation of the LLM interface."""

    def __init__(
        self,
        settings: AppSettings,
        client: AsyncOpenAI | None = None,
    ) -> None:
        if client is None:
            if settings.openai_api_key is None:
                raise ValueError(
                    "APP_OPENAI_API_KEY is required "
                    "for the OpenAI provider"
                )

            client = AsyncOpenAI(
                api_key=(
                    settings.openai_api_key.get_secret_value()
                ),
                timeout=settings.request_timeout_seconds,
            )

        self._settings = settings
        self._client = client

    async def generate(
        self,
        request: LLMRequest,
    ) -> LLMResponse:
        request_options: dict[str, Any] = {
            "model": self._settings.llm_model,
            "input": request.input_text,
            "max_output_tokens": (
                self._settings.llm_max_output_tokens
            ),
        }

        if request.instructions is not None:
            request_options["instructions"] = (
                request.instructions
            )

        started_at = perf_counter()

        response = await self._client.responses.create(
            **request_options,
        )

        latency_seconds = perf_counter() - started_at

        if response.usage is None:
            raise RuntimeError(
                "OpenAI response did not include token usage"
            )

        return LLMResponse(
            text=response.output_text,
            provider="openai",
            model=response.model,
            usage=TokenUsage(
                input_tokens=response.usage.input_tokens,
                output_tokens=response.usage.output_tokens,
                total_tokens=response.usage.total_tokens,
            ),
            latency_seconds=latency_seconds,
            request_id=getattr(
                response,
                "_request_id",
                None,
            ),
        )