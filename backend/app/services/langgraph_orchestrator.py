# backend/app/services/langgraph_orchestrator.py

from langgraph.nodes.graph_definition import build_graph
from langgraph.models.state import AgentState

from ..models.schemas import Source


async def run_orchestration(question: str) -> tuple[str, list[Source]]:
    graph = build_graph()
    initial_state = AgentState(question=question)

    compiled_graph = graph.compile()
    final_state: AgentState = compiled_graph.invoke(initial_state)

    answer = final_state.final_answer or "No answer generated."

    sources: list[Source] = []

    if final_state.documents:
        sources.append(Source(type="document", identifier="azure-search"))

    if final_state.snowflake_rows:
        sources.append(Source(type="snowflake", identifier="snowflake-db"))

    if final_state.graph_results:
        sources.append(Source(type="graph", identifier="neo4j"))

    return answer, sources
