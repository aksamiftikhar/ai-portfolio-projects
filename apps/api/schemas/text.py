"""Request and response schemas for text operations."""

from pydantic import BaseModel, ConfigDict, Field


class TextInspectionRequest(BaseModel):
    """Input accepted by the text inspection endpoint."""

    model_config = ConfigDict(extra="forbid")

    text: str = Field(
        min_length=1,
        max_length=5000,
        description="Text whose basic statistics will be calculated.",
    )

    max_words: int = Field(
        default=100,
        ge=1,
        le=1000,
        description="Maximum number of words accepted for processing.",
    )


class TextInspectionResponse(BaseModel):
    """Public result returned after inspecting text."""

    text: str
    character_count: int = Field(ge=0)
    word_count: int = Field(ge=0)
    within_word_limit: bool

class TextSummarizationRequest(BaseModel):
    """Input accepted by the text summarization endpoint."""

    model_config = ConfigDict(extra="forbid")

    text: str = Field(
        min_length=1, 
        max_length=5000, 
        description="Text to be summarized."
    )

    max_sentences: int = Field(
        minimum=1,
        maximum=10,
        default=3,
        description="Maximum number of sentences in the summary.",
    )

class TextSummarizationResponse(BaseModel):
    """Public result returned after summarizing text."""

    summary: str = Field(
        description="The summarized version of the input text."
    )

    original_character_count: int = Field(
        ge=0,
        description="The number of characters in the original text.",
    )

    summary_character_count: int = Field(
        ge=0,
        description="The number of characters in the summarized text.",
    )

    sentence_count: int = Field(
        ge=0,
        description="The number of sentences in the summarized text.",
    )