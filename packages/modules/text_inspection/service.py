
import re


class TextInspectionService:
    def __init__(self):
        pass

    def summarize(self, text: str, max_sentences: int = 3) -> str:
        """Summarize the input text to a specified number of sentences."""
        
        normalized = " ".join(text.split())
        if not normalized or max_sentences <= 0:
            raise TextInsepectionValidationError("Input text is empty or max_sentences is non-positive.")

        sentences = [s.strip() for s in re.findall(r"[^.!?]+[.!?]|[^.!?]+$", normalized)]
        if not sentences:
            raise TextInspectionSummarizationError("No sentences found in the input text.")

        return " ".join(sentences[:max_sentences])
        