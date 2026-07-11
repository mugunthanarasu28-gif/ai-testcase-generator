from pydantic import BaseModel


class RequirementResponse(BaseModel):
    id: str
    category: str
    priority: str
    text: str

    class Config:
        from_attributes = True
        