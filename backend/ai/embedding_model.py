"""
Sentence Transformer Loader

Loads the embedding model only once during
application startup.
"""

from sentence_transformers import SentenceTransformer

from backend.config import MODEL_NAME


class EmbeddingModel:
    """
    Singleton wrapper around SentenceTransformer.
    """

    _model = None

    @classmethod
    def get_model(cls):
        """
        Returns the loaded SentenceTransformer model.
        """

        if cls._model is None:

            print(f"Loading AI Model: {MODEL_NAME}")

            cls._model = SentenceTransformer(
                MODEL_NAME
            )

            print("AI Model Loaded Successfully")

        return cls._model

    @classmethod
    def encode(cls, text: str):

        model = cls.get_model()

        return model.encode(
            text,
            convert_to_tensor=True
        )