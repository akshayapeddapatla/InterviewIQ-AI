"""
Interview Router
"""

from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from backend.database import get_db

from backend.schemas.interview_schema import InterviewRequest

from backend.services.interview_service import InterviewService

router = APIRouter(
    prefix="/interview",
    tags=["Interview"]
)


@router.post("/start")
def start_interview(
    request: InterviewRequest,
    db: Session = Depends(get_db)
):

    return InterviewService.start_interview(

        db=db,

        candidate_name=request.candidate_name,

        role=request.role,

        difficulty=request.difficulty,

        total_questions=request.total_questions

    )