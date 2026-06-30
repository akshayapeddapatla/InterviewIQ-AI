from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.schemas.interview_schema import ReportRequest
from backend.services.report_service import ReportService

router = APIRouter(
    prefix="/report",
    tags=["Report"]
)

@router.post("/final")
def final_report(
    request: ReportRequest,
    db: Session = Depends(get_db)
):
    return ReportService.generate_report(
        interview_id=request.interview_id,
        db=db
    )