from typing import Annotated

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    StringConstraints,
)


Title = Annotated[
    str,
    StringConstraints(
        strip_whitespace=True,
        min_length=1,
        max_length=120,
    ),
]

Summary = Annotated[
    str,
    StringConstraints(
        strip_whitespace=True,
        min_length=1,
        max_length=400,
    ),
]

KeyPoint = Annotated[
    str,
    StringConstraints(
        strip_whitespace=True,
        min_length=1,
        max_length=160,
    ),
]


class ContentOutline(BaseModel):
    """Validated structured result for a content outline."""

    model_config = ConfigDict(
        extra="forbid",
        frozen=True,
    )

    title: Title
    summary: Summary
    key_points: list[KeyPoint] = Field(
        min_length=3,
        max_length=5,
    )