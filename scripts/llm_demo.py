import asyncio

from packages.core.config import AppSettings
from packages.core.llm import LLMRequest
from packages.core.llm.factory import create_llm_provider

async def run_demo() -> None:
    """Run one real text-generation request."""

    settings = AppSettings()
    provider = create_llm_provider(settings)
    
    request = LLMRequest(
        input_text=(
            "Write a concise headline for an AI consultancy "
            "that builds reliable document intelligence systems."
        ),
        instructions=(
            "Return only one professional headline "
            "containing no more than twelve words."
        ),
    )

    response = await provider.generate(request)

    print("=== GENERATED TEXT ===")
    print(response.text)

    print("\n=== REQUEST METRICS ===")
    print(f"Provider: {response.provider}")
    print(f"Model: {response.model}")
    print(f"Latency: {response.latency_seconds:.3f} seconds")
    print(f"Input tokens: {response.usage.input_tokens}")
    print(f"Output tokens: {response.usage.output_tokens}")
    print(f"Total tokens: {response.usage.total_tokens}")
    print(f"Request ID: {response.request_id or 'not reported'}")


def main() -> None:
    """Provide the synchronous command-line entry point."""

    try:
        asyncio.run(run_demo())
    except ValueError as error:
        raise SystemExit(f"Configuration error: {error}") from error


if __name__ == "__main__":
    main()