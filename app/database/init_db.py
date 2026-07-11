from app.database.database import engine, Base

# Import all models here
from app.models.requirement import Requirement
from app.models.selection import Selection
from app.models.selection_requirement import SelectionRequirement



def create_tables():
    Base.metadata.create_all(bind=engine)
