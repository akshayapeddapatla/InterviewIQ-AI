"""
Text preprocessing utilities.
"""

import re


class TextPreprocessor:
    """
    Utility class for cleaning user input.
    """

    @staticmethod
    def clean_text(text: str) -> str:
        """
        Clean input text before evaluation.
        """

        if not text:
            return ""

        # Convert to lowercase
        text = text.lower()

        # Remove extra spaces
        text = re.sub(r"\s+", " ", text)

        # Remove special characters
        text = re.sub(r"[^a-zA-Z0-9\s]", "", text)

        return text.strip()

    @staticmethod
    def word_count(text: str) -> int:
        """
        Count number of words.
        """

        cleaned = TextPreprocessor.clean_text(text)

        if cleaned == "":
            return 0

        return len(cleaned.split())