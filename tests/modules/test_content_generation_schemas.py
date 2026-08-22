import pytest
from pydantic import ValidationError

from packages.modules.content_generation import (
    ContentOutline,
)


def valid_outline_data() -> dict[str, object]:
    return {
        "title": "Reliable Document Intelligence",
        "summary": (
            "A practical overview of dependable AI document "
            "processing systems."
        ),
        "key_points": [
            "Validate every model response.",
            "Measure latency and token usage.",
            "Keep providers behind a stable interface.",
        ],
    }


def test_content_outline_accepts_valid_data() -> None:
    outline = ContentOutline.model_validate(
        valid_outline_data()
    )

    assert outline.title == "Reliable Document Intelligence"
    assert len(outline.key_points) == 3


@pytest.mark.parametrize(
    ("field_name", "invalid_value"),
    [
        ("title", "   "),
        ("summary", ""),
        (
            "key_points",
            [
                "Valid point",
                "   ",
                "Another valid point",
            ],
        ),
    ],
)
def test_content_outline_rejects_blank_text(
    field_name: str,
    invalid_value: object,
) -> None:
    data = valid_outline_data()
    data[field_name] = invalid_value

    with pytest.raises(ValidationError):
        ContentOutline.model_validate(data)


@pytest.mark.parametrize(
    "key_points",
    [
        ["Only one", "Only two"],
        ["One", "Two", "Three", "Four", "Five", "Six"],
    ],
)
def test_content_outline_rejects_invalid_point_count(
    key_points: list[str],
) -> None:
    data = valid_outline_data()
    data["key_points"] = key_points

    with pytest.raises(ValidationError):
        ContentOutline.model_validate(data)


def test_content_outline_rejects_unexpected_fields() -> None:
    data = valid_outline_data()
    data["unsupported_field"] = "unexpected"

    with pytest.raises(ValidationError):
        ContentOutline.model_validate(data)