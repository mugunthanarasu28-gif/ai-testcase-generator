from typing import Optional

from sqlalchemy.orm import Session

from app.models.requirement import Requirement


def get_requirements(
    db: Session,
    category: Optional[str] = None,
    priority: Optional[str] = None,
):
    """
    Fetch requirements from the database with optional filtering.
    """

    query = db.query(Requirement)

    if category:
        query = query.filter(Requirement.category == category)

    if priority:
        query = query.filter(Requirement.priority == priority)

    return query.all()
def search_requirements(
    db: Session,
    keyword: str,
):
    return (
        db.query(Requirement)
        .filter(
            Requirement.text.ilike(f"%{keyword}%")
        )
        .all()
    )
