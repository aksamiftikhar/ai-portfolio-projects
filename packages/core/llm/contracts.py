from pydantic import BaseModel
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class LLMRequest:
    """Provider-neutral input for one text-generation request."""

    input_text: str
    instructions: str | None = None
    response_schema: type[BaseModel] | None = None

    def __post_init__(self) -> None:
        if not self.input_text.strip():
            raise ValueError("input_text must not be blank")

        if self.response_schema is not None:
            is_pydantic_model = (
                isinstance(self.response_schema, type)
                and issubclass(self.response_schema, BaseModel)
            )

            if not is_pydantic_model:
                raise TypeError(
                    "response_schema must be a Pydantic "
                    "BaseModel subclass"
                )

@dataclass(frozen=True, slots=True)
class TokenUsage:
    """Token accounting reported by an LLM provider."""

    input_tokens: int
    output_tokens: int
    total_tokens: int

    def __post_init__(self) -> None:
        token_counts = (
            self.input_tokens,
            self.output_tokens,
            self.total_tokens,
        )

        if any(count < 0 for count in token_counts):
            raise ValueError("token counts must not be negative")


@dataclass(frozen=True, slots=True)
class LLMResponse:
    """Provider-neutral result of one completed LLM request."""

    text: str
    provider: str
    model: str
    usage: TokenUsage
    latency_seconds: float
    request_id: str | None = None

    def __post_init__(self) -> None:
        if not self.provider.strip():
            raise ValueError("provider must not be blank")

        if not self.model.strip():
            raise ValueError("model must not be blank")

        if self.latency_seconds < 0:
            raise ValueError("latency_seconds must not be negative")