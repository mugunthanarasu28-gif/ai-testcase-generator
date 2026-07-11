from fastapi import APIRouter

from app.service.llm_service import test_connection

router = APIRouter(tags=["LLM"])


@router.get("/llm/test")
def test_llm():
    return {
        "response": test_connection()
    }
