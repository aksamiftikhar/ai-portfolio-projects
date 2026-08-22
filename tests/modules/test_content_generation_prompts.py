from packages.modules.content_generation import (
    CONTENT_OUTLINE_PROMPT,
)


def test_content_outline_prompt_has_stable_identity() -> None:
    assert CONTENT_OUTLINE_PROMPT.name == "content-outline"
    assert CONTENT_OUTLINE_PROMPT.version == "1.0.0"


def test_content_outline_prompt_separates_user_input() -> None:
    rendered = CONTENT_OUTLINE_PROMPT.render(
        topic="Reliable document intelligence",
        audience="Operations managers",
        purpose="Explain business benefits",
    )

    assert "Topic: Reliable document intelligence" in rendered
    assert "Audience: Operations managers" in rendered
    assert "Purpose: Explain business benefits" in rendered
    assert "Follow the supplied response schema exactly" not in (
        rendered
    )