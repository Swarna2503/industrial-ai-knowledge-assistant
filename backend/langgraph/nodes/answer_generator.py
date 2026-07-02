# langgraph/nodes/answer_generator.py
from ..models.state import AgentState


class AnswerGeneratorNode:
    """
    Combines retrieved data into a final answer.
    """

    async def run(self, state: AgentState) -> AgentState:
        parts = []

        if state.documents:
            parts.append(f"Found {len(state.documents)} relevant documents.")

        if state.snowflake_rows:
            parts.append("Retrieved maintenance records from Snowflake.")

        if state.graph_results:
            parts.append("Retrieved graph relationships from Neo4j.")

        if not parts:
            state.final_answer = "No data retrieved."
        else:
            state.final_answer = " ".join(parts)

        return state
