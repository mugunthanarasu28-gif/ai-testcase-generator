from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.database.database import Base
from app.models.requirement import Requirement


class SelectionRequirement(Base):
    __tablename__ = "selection_requirements"

    selection_id = Column(
        Integer,
        ForeignKey("selections.id"),
        primary_key=True
    )

    requirement_id = Column(
        String,
        ForeignKey("requirements.id"),
        primary_key=True
    )

    selection = relationship(
        "Selection",
        back_populates="requirements"
    )
    
requirement = relationship("Requirement")