# langgraph/nodes/supervisor.py
from typing import List
from ..models.state import AgentState


class SupervisorNode:
    """
    Decides which MCP tools should be invoked.
    """

    @staticmethod
    def route(state: AgentState) -> List[str]:
        q = state.question.lower()
        tools = []

        if any(x in q for x in ["manual", "procedure", "document", "guide"]):
            tools.append("search_documents")

        if any(x in q for x in ["maintenance", "serviced", "history", "last service"]):
            tools.append("query_snowflake")

        if any(x in q for x in ["located", "plant", "graph", "relationship"]):
            tools.append("graph_lookup")

        # If nothing matched, default to document search
        if not tools:
            tools.append("search_documents")

        return tools
