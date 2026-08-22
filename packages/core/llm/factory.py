from typing import assert_never

from packages.core.config import AppSettings
from packages.core.llm.gemini_provider import GeminiProvider
from packages.core.llm.openai_provider import OpenAIProvider
from packages.core.llm.provider import LLMProvider


def create_llm_provider(
    settings: AppSettings,
) -> LLMProvider:
    """Construct the LLM provider selected by configuration."""

    if settings.llm_provider == "gemini":
        return GeminiProvider(settings)

    if settings.llm_provider == "openai":
        return OpenAIProvider(settings)

    assert_never(settings.llm_provider)