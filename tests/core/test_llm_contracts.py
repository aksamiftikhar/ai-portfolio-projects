from dataclasses import FrozenInstanceError

import pytest

from packages.core.llm import (
    LLMRequest,
    LLMResponse,
    TokenUsage,
)


def test_llm_request_rejects_blank_input() -> None:
    with pytest.raises(
        ValueError,
        match="input_text must not be blank",
    ):
        LLMRequest(input_text="   ")


@pytest.mark.parametrize(
    ("field_name", "values"),
    [
        ("input_tokens", (-1, 4, 3)),
        ("output_tokens", (4, -1, 3)),
        ("total_tokens", (4, 3, -1)),
    ],
)
def test_token_usage_rejects_negative_counts(
    field_name: str,
    values: tuple[int, int, int],
) -> None:
    with pytest.raises(
        ValueError,
        match="token counts must not be negative",
    ):
        TokenUsage(
            input_tokens=values[0],
            output_tokens=values[1],
            total_tokens=values[2],
        )


def test_llm_response_records_observability_data() -> None:
    usage = TokenUsage(
        input_tokens=12,
        output_tokens=8,
        total_tokens=20,
    )

    response = LLMResponse(
        text="Generated text",
        provider="openai",
        model="test-model",
        usage=usage,
        latency_seconds=0.25,
        request_id="response-123",
    )

    assert response.text == "Generated text"
    assert response.usage.total_tokens == 20
    assert response.latency_seconds == 0.25
    assert response.request_id == "response-123"


def test_llm_contracts_are_immutable() -> None:
    request = LLMRequest(input_text="Generate a headline")

    with pytest.raises(FrozenInstanceError):
        request.input_text = "Changed text"  # type: ignore[misc]