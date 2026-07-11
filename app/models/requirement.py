from sqlalchemy import Column, String
from app.database.database import Base


class Requirement(Base):
    __tablename__ = "requirements"

    id = Column(String, primary_key=True, index=True)
    category = Column(String, nullable=False)
    priority = Column(String, nullable=False)
    text = Column(String, nullable=False)
    