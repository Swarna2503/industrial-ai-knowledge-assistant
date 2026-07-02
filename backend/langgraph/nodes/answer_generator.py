from backend.langgraph.models.state import AgentState

class AnswerGeneratorNode:
    async def run(self, state: AgentState):
        parts = []

        if state.documents:
            parts.append(f"Found {len(state.documents)} relevant documents.")

        if state.snowflake_rows:
            parts.append("Retrieved maintenance records from Snowflake.")

        if state.graph_results:
            parts.append("Retrieved graph relationships from Neo4j.")

        state.final_answer = " ".join(parts) if parts else "No data retrieved."
        return state
