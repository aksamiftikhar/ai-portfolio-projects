from typing import Protocol, runtime_checkable

from packages.core.llm.contracts import (
    LLMRequest,
    LLMResponse,
)


@runtime_checkable
class LLMProvider(Protocol):
    """Interface implemented by asynchronous LLM providers."""

    async def generate(
        self,
        request: LLMRequest,
    ) -> LLMResponse:
        """Generate one response for the supplied request."""
        ...