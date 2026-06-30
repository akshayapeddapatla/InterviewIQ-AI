"""
Evaluation Service
"""

from backend.ai.similarity_model import SimilarityModel


class EvaluationService:
    """
    Evaluates candidate answers using semantic similarity.
    """

    @staticmethod
    def evaluate_answer(
        expected_answer: str,
        user_answer: str
    ):

        # -----------------------------
        # Calculate Similarity
        # -----------------------------
        similarity = SimilarityModel.cosine_similarity(
            expected_answer,
            user_answer
        )

        similarity = round(similarity, 2)

        # -----------------------------
        # Generate Feedback
        # -----------------------------

        if similarity >= 90:

            feedback = (
                "Excellent Answer!\n\n"
                "✔ You explained the concept accurately.\n"
                "✔ The answer covers almost all important points.\n"
                "✔ Good use of technical terminology.\n\n"
                "Keep maintaining this level of explanation."
            )

        elif similarity >= 75:

            feedback = (
                "Good Answer!\n\n"
                "✔ Most concepts are correct.\n"
                "✔ The answer is technically sound.\n\n"
                "Suggestion:\n"
                "Include a practical example or explain the concept in a little more detail."
            )

        elif similarity >= 60:

            feedback = (
                "Average Answer.\n\n"
                "✔ Basic understanding is shown.\n"
                "✔ Some important points are missing.\n\n"
                "Suggestion:\n"
                "Provide more technical details and improve the structure of your answer."
            )

        elif similarity >= 40:

            feedback = (
                "Needs Improvement.\n\n"
                "The answer partially matches the expected response.\n\n"
                "Suggestion:\n"
                "Revise the topic and explain the core concepts with examples."
            )

        else:

            feedback = (
                "Poor Answer.\n\n"
                "The response does not adequately answer the question.\n\n"
                "Suggestion:\n"
                "Study the topic again and practice explaining it in your own words."
            )

        return {

            "similarity_score": similarity,

            "feedback": feedback

        }