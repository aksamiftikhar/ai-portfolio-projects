from pathlib import Path

from packages.modules.file_inspection.exceptions import (
    FileTooLargeError,
    UnsupportedFileTypeError,
)


MAX_FILE_SIZE_BYTES = 1_000_000

ALLOWED_CONTENT_TYPES = {
    "text/plain",
}

ALLOWED_EXTENSIONS = {
    ".txt",
}


class FileInspectionService:
    def inspect(
        self,
        *,
        filename: str | None,
        content_type: str | None,
        content: bytes,
    ) -> dict[str, object]:
        if content_type not in ALLOWED_CONTENT_TYPES:
            raise UnsupportedFileTypeError(
                f"Unsupported file type: {content_type}"
            )

        extension = Path(filename or "").suffix.lower()

        if extension not in ALLOWED_EXTENSIONS:
            raise UnsupportedFileTypeError(
                f"Unsupported file extension: {extension or 'none'}"
            )

        if len(content) > MAX_FILE_SIZE_BYTES:
            raise FileTooLargeError(
                f"File exceeds the maximum allowed size of "
                f"{MAX_FILE_SIZE_BYTES} bytes."
            )

        return {
            "filename": filename,
            "content_type": content_type,
            "size_bytes": len(content),
        }
