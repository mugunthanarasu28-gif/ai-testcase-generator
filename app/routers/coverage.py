from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.service.coverage_service import get_coverage_report

router = APIRouter(
    tags=["Coverage"]
)


@router.get("/coverage-report")
def coverage_report(
    db: Session = Depends(get_db)
):
    return get_coverage_report(db)
