import pytest

from packages.core.llm import PromptTemplate


def make_prompt() -> PromptTemplate:
    return PromptTemplate(
        name="test-prompt",
        version="1.0.0",
        instructions="Return a concise answer.",
        user_template=(
            "Topic: {topic}\nAudience: {audience}"
        ),
    )


def test_prompt_exposes_identity_and_variables() -> None:
    prompt = make_prompt()

    assert prompt.name == "test-prompt"
    assert prompt.version == "1.0.0"
    assert prompt.variables == frozenset(
        {"topic", "audience"}
    )


def test_prompt_renders_cleaned_variables() -> None:
    prompt = make_prompt()

    rendered = prompt.render(
        topic="  Reliable AI  ",
        audience="Developers",
    )

    assert rendered == (
        "Topic: Reliable AI\nAudience: Developers"
    )


def test_prompt_rejects_missing_variables() -> None:
    with pytest.raises(
        ValueError,
        match="missing prompt variables: audience",
    ):
        make_prompt().render(topic="Reliable AI")


def test_prompt_rejects_unexpected_variables() -> None:
    with pytest.raises(
        ValueError,
        match="unexpected prompt variables: purpose",
    ):
        make_prompt().render(
            topic="Reliable AI",
            audience="Developers",
            purpose="Education",
        )


def test_prompt_rejects_blank_variable_values() -> None:
    with pytest.raises(
        ValueError,
        match="'topic' must be a nonblank string",
    ):
        make_prompt().render(
            topic="   ",
            audience="Developers",
        )


def test_prompt_rejects_complex_variable_access() -> None:
    with pytest.raises(
        ValueError,
        match="simple identifiers",
    ):
        PromptTemplate(
            name="unsafe-prompt",
            version="1.0.0",
            instructions="Generate text.",
            user_template="Topic: {user.topic}",
        )