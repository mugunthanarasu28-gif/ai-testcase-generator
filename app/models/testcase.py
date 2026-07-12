from sqlalchemy import Column, Integer, String, ForeignKey, Text
from sqlalchemy.orm import relationship

from app.database.database import Base


class TestCase(Base):
    __tablename__ = "test_cases"

    id = Column(Integer, primary_key=True, index=True)

    requirement_id = Column(
        String,
        ForeignKey("requirements.id")
    )

    test_case_id = Column(String)

    title = Column(String)

    preconditions = Column(Text)

    steps = Column(Text)

    expected_result = Column(Text)

    priority = Column(String)

    requirement = relationship("Requirement")
    