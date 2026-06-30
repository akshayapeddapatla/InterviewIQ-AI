"""
Semantic Similarity Model
"""

from sentence_transformers import util

from backend.ai.embedding_model import EmbeddingModel
from backend.utils.preprocess import TextPreprocessor


class SimilarityModel:

    @staticmethod
    def cosine_similarity(
        expected_answer: str,
        user_answer: str
    ) -> float:
        """
        Returns similarity percentage.
        """

        expected_answer = TextPreprocessor.clean_text(
            expected_answer
        )

        user_answer = TextPreprocessor.clean_text(
            user_answer
        )

        if expected_answer == "" or user_answer == "":
            return 0.0

        embedding1 = EmbeddingModel.encode(
            expected_answer
        )

        embedding2 = EmbeddingModel.encode(
            user_answer
        )

        similarity = util.cos_sim(
            embedding1,
            embedding2
        )

        similarity = float(similarity.item()) * 100

        similarity = max(
            0,
            min(100, similarity)
        )

        return round(similarity, 2)

    @staticmethod
    def generate_feedback(score: float):

        score = round(score, 2)

        if score >= 90:
            return (
                "Excellent Answer!\n\n"
                "Strengths:\n"
                "• Your answer closely matches the expected answer.\n"
                "• You covered the important concepts clearly.\n"
                "• Good use of technical terminology.\n\n"
                "Suggestion:\n"
                "Keep maintaining this level of explanation."
            )

        elif score >= 80:
            return (
                "Very Good Answer!\n\n"
                "Strengths:\n"
                "• You explained most of the important concepts correctly.\n"
                "• The answer is technically accurate.\n\n"
                "Suggestion:\n"
                "Include a practical example or additional details to make your answer stronger."
            )

        elif score >= 70:
            return (
                "Good Answer.\n\n"
                "Strengths:\n"
                "• Basic concepts are explained correctly.\n\n"
                "Suggestion:\n"
                "Add more technical details, examples, or edge cases for a more complete answer."
            )

        elif score >= 60:
            return (
                "Average Answer.\n\n"
                "Strengths:\n"
                "• Shows a basic understanding of the topic.\n\n"
                "Suggestion:\n"
                "Some important concepts are missing. Improve the structure and explanation of your answer."
            )

        elif score >= 40:
            return (
                "Needs Improvement.\n\n"
                "Strengths:\n"
                "• You attempted the question.\n\n"
                "Suggestion:\n"
                "Revise the topic thoroughly and explain the core concepts with relevant examples."
            )

        else:
            return (
                "Poor Answer.\n\n"
                "Suggestion:\n"
                "The response does not sufficiently answer the question. Study the topic again and practice explaining it in your own words before attempting similar questions."
            )