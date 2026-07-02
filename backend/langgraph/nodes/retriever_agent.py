from backend.langgraph.models.state import AgentState
from backend.app.services.mcp_client import MCPClientWrapper

class RetrieverAgentNode:
    def __init__(self):
        self.client = MCPClientWrapper()

    async def run(self, state: AgentState, tools: list[str]):
        question = state.question
        equipment_name = question.split()[-1].strip("?.,")

        if "search_documents" in tools:
            state.documents = await self.client.call_tool(
                "search_documents", {"query": question}
            )

        if "query_database" in tools:
            state.snowflake_rows = await self.client.call_tool(
                "query_database", {"equipment_name": equipment_name}
            )

        if "graph_lookup" in tools:
            state.graph_results = await self.client.call_tool(
                "graph_lookup", {"equipment_name": equipment_name}
            )

        return state
