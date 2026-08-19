"""End-to-end smoke test for the Docker Compose stack."""

import sys

import httpx


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


def main() -> None:
    try:
        api_response = httpx.get(
            "http://localhost:8000/ready",
            timeout=5.0,
        )
    except httpx.HTTPError as exc:
        fail(f"API request failed: {exc}")

    if api_response.status_code != 200:
        fail(
            f"API readiness returned "
            f"{api_response.status_code}: {api_response.text}"
        )

    try:
        api_payload = api_response.json()
    except ValueError:
        fail("API readiness returned invalid JSON.")

    if api_payload != {
        "status": "ready",
        "database": "reachable",
    }:
        fail(f"Unexpected API readiness payload: {api_payload}")

    try:
        ui_response = httpx.get(
            "http://localhost:8501",
            timeout=5.0,
            follow_redirects=True,
        )
    except httpx.HTTPError as exc:
        fail(f"UI request failed: {exc}")

    if ui_response.status_code != 200:
        fail(
            f"UI returned "
            f"{ui_response.status_code}"
        )

    print("PASS: API is ready and PostgreSQL is reachable.")
    print("PASS: Streamlit UI is reachable.")
    print("PASS: Compose smoke test succeeded.")


if __name__ == "__main__":
    main()
