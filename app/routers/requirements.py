from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.models.requirement import Requirement

router = APIRouter()


@router.get("/requirements")
def get_requirements(db: Session = Depends(get_db)):

    requirements = db.query(Requirement).all()

    return requirements
