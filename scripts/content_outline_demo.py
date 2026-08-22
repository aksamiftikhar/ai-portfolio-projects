import asyncio

from packages.core.config import AppSettings
from packages.core.llm.factory import create_llm_provider
from packages.modules.content_generation import (
    ContentGenerationService,
)


async def run_demo() -> None:
    """Generate one structured content outline."""

    settings = AppSettings()
    provider = create_llm_provider(settings)
    service = ContentGenerationService(provider)

    outline = await service.generate_outline(
        topic=(
            "How small businesses can use document "
            "intelligence"
        ),
        audience="Small-business operations managers",
        purpose=(
            "Explain practical benefits without technical "
            "jargon"
        ),
    )
    print(outline)
    print(outline.model_dump_json(indent=2))


def main() -> None:
    asyncio.run(run_demo())


if __name__ == "__main__":
    main()