"""
Evaluation Router
"""

from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from backend.database import get_db

from backend.schemas.interview_schema import AnswerRequest

from backend.services.interview_service import InterviewService

router = APIRouter(
    prefix="/evaluation",
    tags=["Evaluation"]
)


@router.post("/submit-answer")
def submit_answer(
    request: AnswerRequest,
    db: Session = Depends(get_db)
):

    return InterviewService.submit_answer(

        db=db,

        interview_id=request.interview_id,

        question_id=request.question_id,

        user_answer=request.user_answer

    )