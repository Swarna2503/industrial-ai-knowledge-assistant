# langgraph/nodes/retriever_agent.py
from ..models.state import AgentState


class RetrieverAgentNode:
    """
    Executes MCP tool calls.
    For now, returns stubbed data.
    """

    async def run(self, state: AgentState, tools: list[str]) -> AgentState:
        # Stub responses — will be replaced with real MCP calls in Module 3
        if "search_documents" in tools:
            state.documents = [{"title": "Pump Installation Guide", "content": "Stub document content"}]

        if "query_snowflake" in tools:
            state.snowflake_rows = [{"equipment_id": "PumpA", "last_service": "2024-01-10"}]

        if "graph_lookup" in tools:
            state.graph_results = [{"node": "PumpA", "relation": "LOCATED_AT", "target": "Plant1"}]

        return state
