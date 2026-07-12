from fastapi import FastAPI

from app.database.init_db import create_tables
from app.database.database import SessionLocal

# Change this to app.services if you have already moved ingestion.py
from app.service.ingestion import load_requirements

# Routers
from app.routers.requirements import router as requirement_router
from app.routers import selections
from app.routers import llm
from app.routers import testcase as testcase_router
from app.routers import coverage


# Models (only imported so SQLAlchemy registers them)
from app.models import requirement
from app.models import selection
from app.models import selection_requirement
from app.models import testcase as testcase_model



app = FastAPI(
    title="AI Test Case Generator API",
    description="Backend service for generating traceable test cases using LLMs.",
    version="1.0.0",
)


# Register API routers
app.include_router(requirement_router)
app.include_router(selections.router)
app.include_router(llm.router)
app.include_router(testcase_router.router)
app.include_router(coverage.router)



@app.on_event("startup")
def startup():

    create_tables()

    db = SessionLocal()

    load_requirements(db, "data/requirements.json")

    db.close()


@app.get("/")
def root():

    return {
        "message": "Welcome to AI Test Case Generator API"
    }
