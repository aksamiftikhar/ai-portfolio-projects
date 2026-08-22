import asyncio
from time import perf_counter
from typing import Any

from google import genai

from packages.core.config import AppSettings
from packages.core.llm.contracts import (
    LLMRequest,
    LLMResponse,
    TokenUsage,
)


class GeminiProvider:
    """Gemini Interactions API implementation of the LLM interface."""

    def __init__(
        self,
        settings: AppSettings,
        client: genai.Client | None = None,
    ) -> None:
        if client is None:
            if settings.gemini_api_key is None:
                raise ValueError(
                    "APP_GEMINI_API_KEY is required "
                    "for the Gemini provider"
                )

            client = genai.Client(
                api_key=(
                    settings.gemini_api_key.get_secret_value()
                )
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
            "generation_config": {
                "max_output_tokens": (
                    self._settings.llm_max_output_tokens
                ),
            },
            "store": False,
        }

        if request.instructions is not None:
            request_options["system_instruction"] = (
                request.instructions
            )

        if request.response_schema is not None:
            request_options["response_format"] = {
                "type": "text",
                "mime_type": "application/json",
                "schema": (
                    request.response_schema.model_json_schema()
                ),
            }

        started_at = perf_counter()

        interaction = await asyncio.wait_for(
            self._client.aio.interactions.create(
                **request_options,
            ),
            timeout=self._settings.request_timeout_seconds,
        )

        latency_seconds = perf_counter() - started_at

        interaction_status = getattr(
            interaction,
            "status",
            None,
        )

        if interaction_status != "completed":
            interaction_usage = getattr(
                interaction,
                "usage",
                None,
            )

            raise RuntimeError(
                "Gemini interaction did not complete "
                f"(status={interaction_status!r}, "
                "output_tokens="
                f"{getattr(interaction_usage, 'total_output_tokens', None)!r}, "
                "thought_tokens="
                f"{getattr(interaction_usage, 'total_thought_tokens', None)!r})"
            )

        if interaction.usage is None:
            raise RuntimeError(
                "Gemini interaction did not include token usage"
            )

        output_text = getattr(
            interaction,
            "output_text",
            None,
        )

        if not output_text or not output_text.strip():
            raise RuntimeError(
                "Gemini interaction did not include text output"
            )

        if request.response_schema is not None:
            request.response_schema.model_validate_json(
                output_text
            )

        return LLMResponse(
            text=output_text,
            provider="gemini",
            model=(
                getattr(interaction, "model", None)
                or self._settings.llm_model
            ),
            usage=TokenUsage(
                input_tokens=(
                    interaction.usage.total_input_tokens
                ),
                output_tokens=(
                    interaction.usage.total_output_tokens
                ),
                total_tokens=interaction.usage.total_tokens,
            ),
            latency_seconds=latency_seconds,
            request_id=getattr(interaction, "id", None),
        )