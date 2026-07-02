# backend/app/api/routes.py
from fastapi import APIRouter

from ..models.schemas import QueryRequest, QueryResponse
from ..services.langgraph_orchestrator import run_orchestration

router = APIRouter()

@router.get("/health")
async def health_check() -> dict:
    return {"status": "ok"}


@router.post("/query", response_model=QueryResponse)
async def query_assistant(payload: QueryRequest) -> QueryResponse:
    answer, sources = await run_orchestration(payload.question)
    return QueryResponse(answer=answer, sources=sources)
