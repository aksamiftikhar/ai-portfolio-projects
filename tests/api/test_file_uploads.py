from fastapi.testclient import TestClient

from apps.api.main import app


client = TestClient(app)


def test_inspect_text_file() -> None:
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

def test_rejects_unsupported_file_type() -> None:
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


def test_rejects_file_larger_than_limit() -> None:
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

def test_rejects_unsupported_file_extension() -> None:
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


def test_accepts_file_at_exact_size_limit() -> None:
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


def test_exports_inspection_as_json_attachment() -> None:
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


def test_export_reuses_upload_validation() -> None:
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


def test_missing_file_uses_validation_error_contract() -> None:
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