import pytest

from packages.modules.file_inspection.exceptions import (
    FileTooLargeError,
    UnsupportedFileTypeError,
)
from packages.modules.file_inspection.service import (
    MAX_FILE_SIZE_BYTES,
    FileInspectionService,
)


def test_inspects_valid_text_file() -> None:
    service = FileInspectionService()

    result = service.inspect(
        filename="notes.txt",
        content_type="text/plain",
        content=b"Hello world",
    )

    assert result == {
        "filename": "notes.txt",
        "content_type": "text/plain",
        "size_bytes": 11,
    }


def test_rejects_unsupported_extension() -> None:
    service = FileInspectionService()

    with pytest.raises(UnsupportedFileTypeError):
        service.inspect(
            filename="notes.exe",
            content_type="text/plain",
            content=b"Hello world",
        )


def test_rejects_oversized_content() -> None:
    service = FileInspectionService()

    with pytest.raises(FileTooLargeError):
        service.inspect(
            filename="notes.txt",
            content_type="text/plain",
            content=b"x" * (MAX_FILE_SIZE_BYTES + 1),
        )
