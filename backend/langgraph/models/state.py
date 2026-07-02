from pydantic import BaseModel
from typing import List, Dict, Optional

class AgentState(BaseModel):
    question: str
    documents: Optional[List[Dict]] = None
    snowflake_rows: Optional[List[Dict]] = None
    graph_results: Optional[List[Dict]] = None
    final_answer: Optional[str] = None
