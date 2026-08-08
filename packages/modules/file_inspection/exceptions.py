class FileInspectionError(Exception):
    """Base exception for file inspection failures."""


class FileTooLargeError(FileInspectionError):
    """Raised when an uploaded file exceeds the allowed size."""


class UnsupportedFileTypeError(FileInspectionError):
    """Raised when an uploaded file type is not supported."""
