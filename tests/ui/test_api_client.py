import httpx
import pytest

from apps.ui.api_client import (
    APIClientError,
    APIRequestError,
    PortfolioAPIClient,
    TextInspectionResult,
)

def test_inspect_text_posts_request_and_returns_typed_result(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    captured: dict[str, object] = {}

    def fake_post(
        self: httpx.Client,
        url: str,
        *,
        json: dict[str, object],
    ) -> httpx.Response:
        captured["url"] = url
        captured["json"] = json

        return httpx.Response(
            status_code=200,
            json={
                "text": "Hello machine learning",
                "character_count": 22,
                "word_count": 3,
                "within_word_limit": True,
            },
            request=httpx.Request(
                "POST",
                "http://api.test/text/inspect",
            ),
        )

    monkeypatch.setattr(httpx.Client, "post", fake_post)

    client = PortfolioAPIClient(
        base_url="http://api.test",
    )

    try:
        result = client.inspect_text(
            text="Hello machine learning",
            max_words=100,
        )
    finally:
        client.close()

    assert captured["url"] == "/text/inspect"
    assert captured["json"] == {
        "text": "Hello machine learning",
        "max_words": 100,
    }

    assert result == TextInspectionResult(
        text="Hello machine learning",
        character_count=22,
        word_count=3,
        within_word_limit=True,
    )


def test_inspect_text_translates_timeout(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def fake_post(
        self: httpx.Client,
        url: str,
        *,
        json: dict[str, object],
    ) -> httpx.Response:
        raise httpx.ReadTimeout(
            "Request timed out",
            request=httpx.Request(
                "POST",
                "http://api.test/text/inspect",
            ),
        )

    monkeypatch.setattr(httpx.Client, "post", fake_post)

    client = PortfolioAPIClient(
        base_url="http://api.test",
    )

    try:
        with pytest.raises(
            APIClientError,
            match="The API request timed out.",
        ):
            client.inspect_text(
                text="Hello",
                max_words=100,
            )
    finally:
        client.close()


def test_inspect_text_translates_unsuccessful_http_status(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def fake_post(
        self: httpx.Client,
        url: str,
        *,
        json: dict[str, object],
    ) -> httpx.Response:
        return httpx.Response(
            status_code=500,
            json={"detail": "Internal server error"},
            request=httpx.Request(
                "POST",
                "http://api.test/text/inspect",
            ),
        )

    monkeypatch.setattr(httpx.Client, "post", fake_post)

    client = PortfolioAPIClient(
        base_url="http://api.test",
    )

    try:
        with pytest.raises(
            APIClientError,
            match="The API returned an error.",
        ):
            client.inspect_text(
                text="Hello",
                max_words=100,
            )
    finally:
        client.close()


def test_inspect_text_rejects_invalid_response_contract(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def fake_post(
        self: httpx.Client,
        url: str,
        *,
        json: dict[str, object],
    ) -> httpx.Response:
        return httpx.Response(
            status_code=200,
            json={
                "text": "Hello",
                "word_count": 1,
            },
            request=httpx.Request(
                "POST",
                "http://api.test/text/inspect",
            ),
        )

    monkeypatch.setattr(httpx.Client, "post", fake_post)

    client = PortfolioAPIClient(
        base_url="http://api.test",
    )

    try:
        with pytest.raises(
            APIClientError,
            match="The API returned an invalid response.",
        ):
            client.inspect_text(
                text="Hello",
                max_words=100,
            )
    finally:
        client.close()

def test_inspect_text_translates_validation_status(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def fake_post(
        self: httpx.Client,
        url: str,
        *,
        json: dict[str, object],
    ) -> httpx.Response:
        return httpx.Response(
            status_code=422,
            json={
                "code": "request_validation_error",
            },
            request=httpx.Request(
                "POST",
                "http://api.test/text/inspect",
            ),
        )

    monkeypatch.setattr(httpx.Client, "post", fake_post)

    client = PortfolioAPIClient(
        base_url="http://api.test",
    )

    try:
        with pytest.raises(
            APIRequestError,
            match="The API rejected the submitted data.",
        ):
            client.inspect_text(
                text="",
                max_words=100,
            )
    finally:
        client.close()