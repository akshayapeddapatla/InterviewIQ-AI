"""
Random question selection.
"""

import random


class QuestionRandomizer:

    @staticmethod
    def filter_by_difficulty(
        questions,
        difficulty
    ):
        """
        Filter questions by difficulty.
        """

        return [
            question
            for question in questions
            if question["difficulty"].lower()
            == difficulty.lower()
        ]

    @staticmethod
    def random_questions(
        questions,
        total_questions
    ):
        """
        Randomly select interview questions.
        """

        if len(questions) <= total_questions:

            random.shuffle(questions)

            return questions

        return random.sample(
            questions,
            total_questions
        )