"""
Report Service

Generates the final interview report by
evaluating all answers after the interview
is completed.
"""

from sqlalchemy.orm import Session

from backend.models.interview import Interview
from backend.models.answer import Answer

from backend.services.evaluation_service import EvaluationService


class ReportService:

    @staticmethod
    def generate_report(interview_id: int, db: Session):

        interview = (
            db.query(Interview)
            .filter(Interview.id == interview_id)
            .first()
        )

        if not interview:
            return {"error": "Interview not found"}

        answers = (
            db.query(Answer)
            .filter(Answer.interview_id == interview_id)
            .all()
        )

        if not answers:
            return {"error": "No answers found"}

        # =====================================
        # Evaluate All Answers
        # =====================================

        total_score = 0

        topic_analysis = {}

        for answer in answers:

            evaluation = EvaluationService.evaluate_answer(

                expected_answer=answer.expected_answer,

                user_answer=answer.user_answer

            )

            answer.similarity_score = evaluation["similarity_score"]

            answer.feedback = evaluation["feedback"]

            total_score += answer.similarity_score

            if answer.topic not in topic_analysis:

                topic_analysis[answer.topic] = []

            topic_analysis[answer.topic].append(
                answer.similarity_score
            )

        db.commit()

        # =====================================
        # Average Score
        # =====================================

        average_score = round(
            total_score / len(answers),
            2
        )

        # =====================================
        # Recommendation
        # =====================================

        if average_score >= 90:

            recommendation = "Excellent"

        elif average_score >= 80:

            recommendation = "Very Good"

        elif average_score >= 70:

            recommendation = "Good"

        elif average_score >= 60:

            recommendation = "Average"

        elif average_score >= 40:

            recommendation = "Needs Improvement"

        else:

            recommendation = "Beginner"

        # =====================================
        # Topic Analysis
        # =====================================

        topic_analysis = {

            topic: round(sum(scores) / len(scores), 2)

            for topic, scores in topic_analysis.items()

        }

        # =====================================
        # Strengths
        # =====================================

        strengths = []

        if average_score >= 80:

            strengths.extend([

                "Excellent technical knowledge",

                "Strong problem solving",

                "Clear communication"

            ])

        elif average_score >= 60:

            strengths.extend([

                "Good understanding of concepts",

                "Able to explain answers",

                "Consistent performance"

            ])

        else:

            strengths.extend([

                "Basic understanding of concepts"

            ])

        # =====================================
        # Weaknesses
        # =====================================

        weaknesses = []

        for topic, score in topic_analysis.items():

            if score < 60:

                weaknesses.append(topic)

        if average_score < 50:

            weaknesses.append("Communication Skills")

        # =====================================
        # Final Report
        # =====================================

        return {

            "candidate_name": interview.candidate_name,

            "role": interview.role.replace("_", " ").title(),

            "difficulty": interview.difficulty.title(),

            "total_questions": interview.total_questions,

            "average_score": average_score,

            "recommendation": recommendation,

            "strengths": strengths,

            "weaknesses": weaknesses,

            "topic_analysis": topic_analysis

        }