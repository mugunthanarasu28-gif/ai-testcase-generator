from app.schemas.selection import SelectionResponse


def selection_to_response(selection):

    return SelectionResponse(
        id=selection.id,
        name=selection.name,
        created_at=selection.created_at,
        requirements=[
            item.requirement_id
            for item in selection.requirements
        ],
    )
