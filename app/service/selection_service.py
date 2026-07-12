from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.selection import Selection
from app.models.selection_requirement import SelectionRequirement
from app.models.requirement import Requirement

from app.schemas import selection
from app.schemas.selection import SelectionCreate
from app.utils.mapper import selection_to_response
from app.utils.logger import logger



def create_selection(
    db: Session,
    selection_data: SelectionCreate,
    
):
    logger.info(f"Creating selection: {selection_data.name}")
    logger.info(f"Selection created successfully with ID {selection.id}")
    """
    Create a new selection and associate it with existing requirements.
    """
def get_all_selections(db: Session):

    selections = db.query(Selection).all()

    return [
        selection_to_response(selection)
        for selection in selections
    ]
def get_selection_by_id(
    db: Session,
    selection_id: int,
):

    selection = (
        db.query(Selection)
        .filter(
            Selection.id == selection_id
        )
        .first()
    )

    if selection is None:
        raise HTTPException(
            status_code=404,
            detail="Selection not found."
        )

    return selection_to_response(selection)
def get_selection_requirements(
    db: Session,
    selection_id: int,
):
    selection = (
        db.query(Selection)
        .filter(Selection.id == selection_id)
        .first()
    )

    if selection is None:
        raise HTTPException(
            status_code=404,
            detail="Selection not found."
        )

    return [
        {
            "id": item.requirement.id,
            "text": item.requirement.text,
            "category": item.requirement.category,
            "priority": item.requirement.priority,
        }
        for item in selection.requirements
    ]


    # Validate all requirement IDs
    requirements = (
        db.query(Requirement)
        .filter(
            Requirement.id.in_(selection_data.requirements)
        )
        .all()
    )

    if len(requirements) != len(selection_data.requirements):
        raise HTTPException(
            status_code=400,
            detail="One or more requirement IDs are invalid."
        )

    # Create Selection
    selection = Selection(
        name=selection_data.name
    )

    db.add(selection)
    db.flush()

    # Create relationship rows
    for requirement_id in selection_data.requirements:

        db.add(
            SelectionRequirement(
                selection_id=selection.id,
                requirement_id=requirement_id
            )
        )

    db.commit()
    db.refresh(selection)

    return selection_to_response(selection)

