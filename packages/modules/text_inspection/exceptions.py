class TextInspectionError(Exception):
    """Base class for exceptions in the text inspection module."""
    pass

class TextInspectionValidationError(TextInspectionError):
    """Raised when the input text fails validation checks."""
    pass

class TextInspectionSummarizationError(TextInspectionError):
    """Raised when an error occurs during text summarization."""
    pass
