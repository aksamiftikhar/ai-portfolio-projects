"""Tests for text API endpoints."""

from fastapi.testclient import TestClient

from apps.api.main import app


client = TestClient(app)


def test_inspect_text_returns_statistics() -> None:
    response = client.post(
        "/text/inspect",
        json={
            "text": "Applied AI engineering",
            "max_words": 5,
        },
    )

    assert response.status_code == 200
    assert response.json() == {
        "text": "Applied AI engineering",
        "character_count": 22,
        "word_count": 3,
        "within_word_limit": True,
    }


def test_inspect_text_uses_default_word_limit() -> None:
    response = client.post(
        "/text/inspect",
        json={"text": "one two three"},
    )

    assert response.status_code == 200
    assert response.json()["within_word_limit"] is True


def test_inspect_text_reports_exceeded_word_limit() -> None:
    response = client.post(
        "/text/inspect",
        json={
            "text": "one two three four",
            "max_words": 3,
        },
    )

    assert response.status_code == 200
    assert response.json()["word_count"] == 4
    assert response.json()["within_word_limit"] is False


def test_inspect_text_rejects_missing_text() -> None:
    response = client.post(
        "/text/inspect",
        json={"max_words": 10},
    )

    assert response.status_code == 422
    assert response.json() == {
        "error": {
            "code": "request_validation_error",
            "message": "The request contains invalid data.",
            "details": [
                {
                    "field": "text",
                    "message": "Field required",
                    "error_type": "missing",
                }
            ],
        }
    }


def test_inspect_text_rejects_empty_text() -> None:
    response = client.post(
        "/text/inspect",
        json={"text": ""},
    )

    assert response.status_code == 422


def test_inspect_text_rejects_word_limit_below_minimum() -> None:
    response = client.post(
        "/text/inspect",
        json={
            "text": "Valid text",
            "max_words": 0,
        },
    )

    assert response.status_code == 422


def test_inspect_text_rejects_word_limit_above_maximum() -> None:
    response = client.post(
        "/text/inspect",
        json={
            "text": "Valid text",
            "max_words": 1001,
        },
    )

    assert response.status_code == 422


def test_inspect_text_rejects_unknown_fields() -> None:
    response = client.post(
        "/text/inspect",
        json={
            "text": "Valid text",
            "unexpected_field": "not allowed",
        },
    )

    assert response.status_code == 422


def test_inspect_text_documents_validation_error_response() -> None:
    openapi_schema = app.openapi()
    responses = openapi_schema["paths"]["/text/inspect"]["post"]["responses"]

    assert "422" in responses
    assert responses["422"]["description"] == "Request validation failed"
    assert responses["422"]["content"]["application/json"]["schema"] == {
        "$ref": "#/components/schemas/ValidationErrorResponse"
    }


def test_inspect_text_documents_validation_error_response() -> None:
    openapi_schema = app.openapi()
    responses = openapi_schema["paths"]["/text/inspect"]["post"]["responses"]

    assert "422" in responses
    assert responses["422"]["description"] == "Request validation failed"
    assert responses["422"]["content"]["application/json"]["schema"] == {
        "$ref": "#/components/schemas/ValidationErrorResponse"
    }
