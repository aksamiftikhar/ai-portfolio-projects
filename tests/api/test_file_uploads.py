from fastapi.testclient import TestClient

from packages.modules.file_inspection.exceptions import FileTooLargeError

from collections.abc import Iterator
from unittest.mock import Mock

import pytest

from apps.api.dependencies import get_file_inspection_service
from apps.api.main import app
from packages.modules.file_inspection.service import FileInspectionService


@pytest.fixture(scope="function")
def mock_file_inspection_service() -> Iterator[Mock]:
    service = Mock(spec=FileInspectionService)

    app.dependency_overrides[get_file_inspection_service] = lambda: service

    yield service

    app.dependency_overrides.pop(
        get_file_inspection_service,
        None,
    )


def test_inspect_text_file(client: TestClient) -> None:
    response = client.post(
        "/files/inspect",
        files={
            "file": (
                "notes.txt",
                b"Hello world",
                "text/plain",
            )
        },
    )

    assert response.status_code == 200
    assert response.json() == {
        "filename": "notes.txt",
        "content_type": "text/plain",
        "size_bytes": 11,
    }

def test_rejects_unsupported_file_type(client: TestClient) -> None:
    response = client.post(
        "/files/inspect",
        files={
            "file": (
                "image.png",
                b"fake-image-data",
                "image/png",
            )
        },
    )

    assert response.status_code == 415
    assert response.json()["code"] == "unsupported_file_type"


def test_rejects_file_larger_than_limit(client: TestClient) -> None:
    response = client.post(
        "/files/inspect",
        files={
            "file": (
                "large.txt",
                b"x" * 1_000_001,
                "text/plain",
            )
        },
    )

    assert response.status_code == 413
    assert response.json()["code"] == "file_too_large"

def test_rejects_unsupported_file_extension(client: TestClient) -> None:
    response = client.post(
        "/files/inspect",
        files={
            "file": (
                "notes.exe",
                b"Hello world",
                "text/plain",
            )
        },
    )

    assert response.status_code == 415
    assert response.json()["code"] == "unsupported_file_type"


def test_accepts_file_at_exact_size_limit(client: TestClient) -> None:
    response = client.post(
        "/files/inspect",
        files={
            "file": (
                "large.txt",
                b"x" * 1_000_000,
                "text/plain",
            )
        },
    )

    assert response.status_code == 200
    assert response.json()["size_bytes"] == 1_000_000


def test_exports_inspection_as_json_attachment(client: TestClient) -> None:
    response = client.post(
        "/files/inspect/export",
        files={
            "file": (
                "notes.txt",
                b"Hello world",
                "text/plain",
            )
        },
    )

    assert response.status_code == 200

    assert response.headers["content-type"].startswith(
        "application/json"
    )

    assert response.headers["content-disposition"] == (
        'attachment; filename="inspection-result.json"'
    )

    assert response.json() == {
        "filename": "notes.txt",
        "content_type": "text/plain",
        "size_bytes": 11,
    }


def test_export_reuses_upload_validation(client: TestClient) -> None:
    response = client.post(
        "/files/inspect/export",
        files={
            "file": (
                "image.png",
                b"fake-image-data",
                "image/png",
            )
        },
    )

    assert response.status_code == 415
    assert response.json()["code"] == "unsupported_file_type"


def test_missing_file_uses_validation_error_contract(client: TestClient) -> None:
    response = client.post("/files/inspect")

    assert response.status_code == 422

    body = response.json()

    assert body["error"]["code"] == "request_validation_error"
    assert body["error"]["message"] == "The request contains invalid data."
    assert body["error"]["details"] == [
        {
            "field": "file",
            "message": "Field required",
            "error_type": "missing",
        }
    ]


def test_inspect_endpoint_uses_injected_service(
    client: TestClient,
    mock_file_inspection_service: Mock,
) -> None:
    mock_file_inspection_service.inspect.return_value = {
        "filename": "notes.txt",
        "content_type": "text/plain",
        "size_bytes": 999,
    }

    response = client.post(
        "/files/inspect",
        files={
            "file": (
                "notes.txt",
                b"Hello world",
                "text/plain",
            )
        },
    )

    assert response.status_code == 200

    assert response.json() == {
        "filename": "notes.txt",
        "content_type": "text/plain",
        "size_bytes": 999,
    }

    mock_file_inspection_service.inspect.assert_called_once_with(
        filename="notes.txt",
        content_type="text/plain",
        content=b"Hello world",
    )



def test_file_too_large_exception_is_mapped_to_413(
    client: TestClient,
    mock_file_inspection_service: Mock,
) -> None:
    mock_file_inspection_service.inspect.side_effect = FileTooLargeError(
        "File exceeds the maximum allowed size."
    )

    response = client.post(
        "/files/inspect",
        files={
            "file": (
                "notes.txt",
                b"Hello world",
                "text/plain",
            )
        },
    )

    assert response.status_code == 413
    assert response.json()["code"] == "file_too_large"

    mock_file_inspection_service.inspect.assert_called_once_with(
        filename="notes.txt",
        content_type="text/plain",
        content=b"Hello world",
    )

def test_mock_fixture_inspect_export(
        client: TestClient,
        mock_file_inspection_service: Mock
):
    mock_file_inspection_service.inspect.return_value = {
        "filename": "report.txt",
        "content_type": "text/plain",
        "size_bytes": 123,
    }

    response = client.post(
        "/files/inspect/export",
        files={
            "file": (
                "report.txt",
                b"Report content",
                "text/plain",
            )
        }
    )

    print(response.status_code)
    print(response.json())

    assert response.status_code == 200

    assert response.headers["content-type"].startswith(
        "application/json"
    )

    assert response.headers["content-disposition"] == (
        'attachment; filename="inspection-result.json"'
    )

    assert response.json() == {
        "filename": "report.txt",
        "content_type": "text/plain",
        "size_bytes": 123,
    }

    mock_file_inspection_service.inspect.assert_called_once_with(
        filename="report.txt",
        content_type="text/plain",
        content=b"Report content",        
    )
