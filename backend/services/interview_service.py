"""
Interview Service

Handles the complete interview workflow.
"""

from sqlalchemy.orm import Session

from backend.models.interview import Interview
from backend.models.interview_question import InterviewQuestion
from backend.models.answer import Answer

from backend.routers import interview
from backend.services.question_service import QuestionService


class InterviewService:

    @staticmethod
    def start_interview(
        db: Session,
        candidate_name: str,
        role: str,
        difficulty: str,
        total_questions: int
    ):

        questions = QuestionService.get_questions(
            role=role,
            difficulty=difficulty,
            total_questions=total_questions
        )

        interview = Interview(
            candidate_name=candidate_name,
            role=role,
            difficulty=difficulty,
            total_questions=total_questions,
            current_question=1,
            status="IN_PROGRESS"
        )

        db.add(interview)
        db.commit()
        db.refresh(interview)

        # Save selected questions
        for index, question in enumerate(questions, start=1):

            interview_question = InterviewQuestion(

                interview_id=interview.id,

                question_id=question["id"],

                question_order=index,

                topic=question["topic"],

                difficulty=question["difficulty"],

                question=question["question"],

                expected_answer=question["expected_answer"]

            )

            db.add(interview_question)

        db.commit()

        first_question = db.query(
            InterviewQuestion
        ).filter(

            InterviewQuestion.interview_id == interview.id,

            InterviewQuestion.question_order == 1

        ).first()

        return {

            "interview_id": interview.id,

            "candidate_name": interview.candidate_name,

            "role": interview.role,

            "difficulty": interview.difficulty,

            "total_questions": interview.total_questions,

            "question": {

                "question_id": first_question.question_id,

                "question_order": first_question.question_order,

                "question": first_question.question,

                "topic": first_question.topic,

                "difficulty": first_question.difficulty

            }

        }

    @staticmethod
    def submit_answer(

        db: Session,

        interview_id: int,

        question_id: int,

        user_answer: str

    ):

        interview = db.query(Interview).filter(
            Interview.id == interview_id
        ).first()

        if interview is None:
            raise Exception("Interview not found")

        current_question = db.query(
            InterviewQuestion
        ).filter(

            InterviewQuestion.interview_id == interview_id,

            InterviewQuestion.question_id == question_id

        ).first()

        if current_question is None:
            raise Exception("Question not found")

        # Save Answer Only (No Evaluation)

        answer = Answer(

            interview_id=interview_id,

            question_id=current_question.question_id,

            topic=current_question.topic,

            difficulty=current_question.difficulty,

            question=current_question.question,

            expected_answer=current_question.expected_answer,

            user_answer=user_answer,

            similarity_score=0,

            feedback=""

        )

        db.add(answer)
        print("Current Question Order:", interview.current_question)
        print("Current Question ID:", current_question.question_id)
        print("Total Questions:", interview.total_questions)

        # Move to next question

        interview.current_question += 1
        print("After Increment:", interview.current_question)

        db.commit()
        db.refresh(interview)

        # Load next question

        next_question = db.query(
            InterviewQuestion
        ).filter(

            InterviewQuestion.interview_id == interview_id,

            InterviewQuestion.question_order == interview.current_question

        ).first()
        print("Next Question:", next_question)

        # Interview completed

        if next_question is None:

            interview.status = "COMPLETED"

            db.commit()

            return {

                "completed": True,

                "message": "Interview Completed"

            }

        # Return next question

        return {

            "completed": False,

            "next_question": {

                "question_id": next_question.question_id,

                "question_order": next_question.question_order,

                "question": next_question.question,

                "topic": next_question.topic,

                "difficulty": next_question.difficulty

            }

        }