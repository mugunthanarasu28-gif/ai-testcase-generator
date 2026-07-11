from typing import Optional

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.database.dependencies import get_db
from app.models.requirement import Requirement
from app.schemas.requirement import RequirementResponse
from app.service.requirement_service import (
    get_requirements as get_requirements_service,
    search_requirements as search_requirements_service,
)


router = APIRouter()


@router.get(
    "/requirements",
    response_model=list[RequirementResponse]
)
def get_requirements(
    category: Optional[str] = None,
    priority: Optional[str] = None,
    db: Session = Depends(get_db),
):

    return get_requirements_service(
        db=db,
        category=category,
        priority=priority,
    )


    query = db.query(Requirement)

    if category:
        query = query.filter(Requirement.category == category)

    if priority:
        query = query.filter(Requirement.priority == priority)

    requirements = query.all()

    return requirements

@router.get(
    "/requirements/search",
    response_model=list[RequirementResponse]
)
def search_requirements(
    q: str,
    db: Session = Depends(get_db),
):

    return search_requirements_service(
        db=db,
        keyword=q,
    )


    return results
