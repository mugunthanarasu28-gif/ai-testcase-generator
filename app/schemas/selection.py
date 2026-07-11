from datetime import datetime
from typing import List

from pydantic import BaseModel


class SelectionCreate(BaseModel):
    name: str
    requirements: List[str]


class SelectionResponse(BaseModel):
    id: int
    name: str
    created_at: datetime
    requirements: List[str]

    class Config:
        from_attributes = True
        