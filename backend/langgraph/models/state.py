# langgraph/models/state.py
from typing import Optional, List, Dict
from pydantic import BaseModel


class AgentState(BaseModel):
    question: str
    documents: Optional[List[Dict]] = None
    snowflake_rows: Optional[List[Dict]] = None
    graph_results: Optional[List[Dict]] = None
    final_answer: Optional[str] = None
