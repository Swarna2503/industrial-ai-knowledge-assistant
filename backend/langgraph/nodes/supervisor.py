from backend.langgraph.models.state import AgentState

class SupervisorNode:
    def route(self, state: AgentState):
        q = state.question.lower()
        tools = []

        if any(x in q for x in ["manual", "procedure", "document"]):
            tools.append("search_documents")

        if any(x in q for x in ["maintenance", "serviced", "history"]):
            tools.append("query_database")

        if any(x in q for x in ["located", "plant", "graph"]):
            tools.append("graph_lookup")

        if not tools:
            tools.append("search_documents")

        return tools
