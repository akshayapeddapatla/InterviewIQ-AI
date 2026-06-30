"""
Request Schemas
"""

from pydantic import BaseModel, Field
from typing import Optional

from backend.config import (
    MIN_QUESTIONS,
    MAX_QUESTIONS,
)


class InterviewRequest(BaseModel):
    """
    Start Interview Request
    """

    candidate_name: str = Field(
        ...,
        min_length=2,
        max_length=100
    )

    role: str

    difficulty: str

    total_questions: int = Field(
        default=10,
        ge=MIN_QUESTIONS,
        le=MAX_QUESTIONS
    )


class AnswerRequest(BaseModel):
    """
    Submit Answer Request
    """

    interview_id: int

    question_id: int

    user_answer: str = Field(
        ...,
        min_length=1
    )


class ReportRequest(BaseModel):
    """
    Final Report Request
    """

    interview_id: int