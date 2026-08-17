"""HTTP client used by the Streamlit application."""

from dataclasses import dataclass

import httpx


@dataclass(frozen=True)
class TextInspectionResult:
    """Text inspection result returned by the backend API."""

    text: str
    character_count: int
    word_count: int
    within_word_limit: bool


class APIClientError(Exception):
    """Raised when the UI cannot obtain a valid API result."""

class APIRequestError(APIClientError):
    """Raised when the API rejects a request."""
    

class PortfolioAPIClient:
    """Client for communicating with the portfolio FastAPI backend."""

    def __init__(
        self,
        base_url: str,
        timeout_seconds: float = 5.0,
        client: httpx.Client | None = None,
    ) -> None:
        self._client = client or httpx.Client(
            base_url=base_url,
            timeout=timeout_seconds,
        )

    def inspect_text(
        self,
        *,
        text: str,
        max_words: int,
    ) -> TextInspectionResult:
        """Submit text to the backend inspection endpoint."""
        try:
            response = self._client.post(
                "/text/inspect",
                json={
                    "text": text,
                    "max_words": max_words,
                },
            )
            response.raise_for_status()

        except httpx.TimeoutException as exc:
            raise APIClientError(
                "The API request timed out."
            ) from exc

        except httpx.HTTPStatusError as exc:
            if exc.response.status_code == 422:
                raise APIRequestError(
                    "The API rejected the submitted data."
                ) from exc

            raise APIClientError(
                "The API returned an error."
            ) from exc

        except httpx.HTTPError as exc:
            raise APIClientError(
                "Unable to communicate with the API."
            ) from exc

        try:
            payload = response.json()

            return TextInspectionResult(
                text=payload["text"],
                character_count=payload["character_count"],
                word_count=payload["word_count"],
                within_word_limit=payload["within_word_limit"],
            )

        except (ValueError, KeyError, TypeError) as exc:
            raise APIClientError(
                "The API returned an invalid response."
            ) from exc

    def close(self) -> None:
        """Release the underlying HTTP client resources."""
        self._client.close()
