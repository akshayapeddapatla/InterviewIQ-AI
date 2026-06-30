"""
Question Service

Loads interview questions based on
role and difficulty.
"""

from backend.config import SUPPORTED_ROLES
from backend.utils.helper import load_dataset
from backend.utils.randomizer import QuestionRandomizer


class QuestionService:
    """
    Handles question retrieval.
    """

    @staticmethod
    def get_questions(
        role: str,
        difficulty: str,
        total_questions: int
    ):
        """
        Returns random interview questions.
        """

        role = role.lower()

        if role not in SUPPORTED_ROLES:
            raise ValueError(
                f"Unsupported role: {role}"
            )

        dataset = load_dataset(role)

        filtered_questions = (
            QuestionRandomizer.filter_by_difficulty(
                dataset,
                difficulty
            )
        )

        if len(filtered_questions) == 0:
            raise ValueError(
                f"No {difficulty} questions found."
            )

        questions = (
            QuestionRandomizer.random_questions(
                filtered_questions,
                total_questions
            )
        )

        return questions