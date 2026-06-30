"""
Response Schemas
"""

from pydantic import BaseModel
from typing import Optional
from typing import List
from typing import Dict


class QuestionResponse(BaseModel):

    interview_id: int

    question_id: int

    topic: str

    difficulty: str

    question: str


class EvaluationResponse(BaseModel):

    similarity_score: float

    feedback: str

    next_question: Optional[QuestionResponse] = None

    interview_completed: bool


class ReportResponse(BaseModel):

    candidate_name: str

    role: str

    difficulty: str

    total_questions: int

    average_score: float

    recommendation: str

    topic_analysis: Dict[str, float]