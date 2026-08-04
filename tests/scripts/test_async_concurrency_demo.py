"""Tests for the asynchronous concurrency demonstration."""

import asyncio

from scripts.async_concurrency_demo import (
    run_concurrently,
    run_sequentially,
    simulate_external_request,
)


EXPECTED_RESULTS = [
    "request-1: success",
    "request-2: success",
    "request-3: success",
]


def test_simulated_external_request_returns_success() -> None:
    result = asyncio.run(
        simulate_external_request(
            request_name="test-request",
            delay_seconds=0,
        )
    )

    assert result == "test-request: success"


def test_sequential_execution_returns_all_results() -> None:
    results = asyncio.run(
        run_sequentially(delay_seconds=0)
    )

    assert results == EXPECTED_RESULTS


def test_concurrent_execution_returns_all_results() -> None:
    results = asyncio.run(
        run_concurrently(delay_seconds=0)
    )

    assert results == EXPECTED_RESULTS
