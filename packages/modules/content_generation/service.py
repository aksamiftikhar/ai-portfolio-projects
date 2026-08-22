from packages.core.llm.contracts import LLMRequest
from packages.core.llm.provider import LLMProvider
from packages.modules.content_generation.prompts import (
    CONTENT_OUTLINE_PROMPT,
)
from packages.modules.content_generation.schemas import (
    ContentOutline,
)


class ContentGenerationService:
    """Generate validated content assets through an LLM provider."""

    def __init__(self, provider: LLMProvider) -> None:
        self._provider = provider

    async def generate_outline(
        self,
        *,
        topic: str,
        audience: str,
        purpose: str,
    ) -> ContentOutline:
        """Generate and validate one content outline."""

        input_text = CONTENT_OUTLINE_PROMPT.render(
            topic=topic,
            audience=audience,
            purpose=purpose,
        )

        response = await self._provider.generate(
            LLMRequest(
                input_text=input_text,
                instructions=(
                    CONTENT_OUTLINE_PROMPT.instructions
                ),
                response_schema=ContentOutline,
            )
        )

        return ContentOutline.model_validate_json(
            response.text
        )