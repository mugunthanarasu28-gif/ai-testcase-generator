from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.dependencies import get_db

from app.service.selection_service import (
    get_selection_requirements,
)

from app.service.llm_service import (
    generate_test_cases,
)

router = APIRouter(tags=["Test Cases"])


@router.post("/generate-testcases/{selection_id}")
def generate(
    selection_id: int,
    db: Session = Depends(get_db),
):
    try:
        requirements = get_selection_requirements(db, selection_id)
        return generate_test_cases(requirements)

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    