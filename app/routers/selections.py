from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.schemas.selection import (
    SelectionCreate,
    SelectionResponse,
)
from app.service.selection_service import (
    create_selection,
    get_all_selections,
    get_selection_by_id,
)


router = APIRouter(tags=["Selections"])


@router.post(
    "/selections",
    response_model=SelectionResponse,
)
def create_new_selection(
    selection: SelectionCreate,
    db: Session = Depends(get_db),
):
    return create_selection(db, selection)


@router.get(
    "/selections",
    response_model=list[SelectionResponse],
)
def get_selections(
    db: Session = Depends(get_db),
):
    return get_all_selections(db)

@router.get(
    "/selections/{selection_id}",
    response_model=SelectionResponse,
)
def get_selection(
    selection_id: int,
    db: Session = Depends(get_db),
):
    return get_selection_by_id(
        db,
        selection_id,
    )
