from fastapi import FastAPI

from app.database.init_db import create_tables
from app.database.database import SessionLocal
from app.service.ingestion import load_requirements
from app.routers.requirements import router as requirement_router
from app.routers import selections
from app.routers import llm



app = FastAPI(
    title="AI Test Case Generator API",
    description="Backend service for generating traceable test cases using LLMs.",
    version="1.0.0",
)

app.include_router(requirement_router)
app.include_router(selections.router)
app.include_router(llm.router)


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
