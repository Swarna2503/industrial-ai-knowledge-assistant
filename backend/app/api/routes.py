from fastapi import APIRouter
from backend.app.models.schemas import QueryRequest, QueryResponse
from backend.app.services.langgraph_orchestrator import run_orchestration

router = APIRouter()

@router.get("/health")
async def health():
    return {"status": "ok"}

@router.post("/query", response_model=QueryResponse)
async def query(payload: QueryRequest):
    answer, sources = await run_orchestration(payload.question)
    return QueryResponse(answer=answer, sources=sources)
