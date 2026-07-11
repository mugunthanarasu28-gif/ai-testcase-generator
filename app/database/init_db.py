from app.database.database import engine, Base

# Import all models here
from app.models.requirement import Requirement


def create_tables():
    Base.metadata.create_all(bind=engine)
    