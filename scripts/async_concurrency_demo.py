"""Demonstrate sequential and concurrent asynchronous I/O."""

import asyncio
from time import perf_counter


async def simulate_external_request(
    request_name: str,
    delay_seconds: float,
) -> str:
    """
    Simulate an I/O operation such as an HTTP request.

    asyncio.sleep represents non-blocking waiting. During this wait,
    the event loop may execute another coroutine.
    """
    print(f"Starting {request_name}")

    await asyncio.sleep(delay_seconds)

    print(f"Completed {request_name}")
    return f"{request_name}: success"


async def run_sequentially(
    delay_seconds: float = 0.5,
) -> list[str]:
    """Wait for each simulated request before starting the next."""
    results: list[str] = []

    for request_number in range(1, 4):
        result = await simulate_external_request(
            request_name=f"request-{request_number}",
            delay_seconds=delay_seconds,
        )
        results.append(result)

    return results


async def run_concurrently(
    delay_seconds: float = 0.5,
) -> list[str]:
    """Start the simulated requests and wait for them together."""
    return list(
        await asyncio.gather(
            simulate_external_request(
                "request-1",
                delay_seconds,
            ),
            simulate_external_request(
                "request-2",
                delay_seconds,
            ),
            simulate_external_request(
                "request-3",
                delay_seconds,
            ),
        )
    )


async def main() -> None:
    """Run and time both execution strategies."""
    print("=== SEQUENTIAL EXECUTION ===")
    sequential_start = perf_counter()
    sequential_results = await run_sequentially()
    sequential_duration = perf_counter() - sequential_start

    print(f"Results: {sequential_results}")
    print(f"Duration: {sequential_duration:.2f} seconds")

    print("\n=== CONCURRENT EXECUTION ===")
    concurrent_start = perf_counter()
    concurrent_results = await run_concurrently()
    concurrent_duration = perf_counter() - concurrent_start

    print(f"Results: {concurrent_results}")
    print(f"Duration: {concurrent_duration:.2f} seconds")


if __name__ == "__main__":
    asyncio.run(main())
