from backend.langgraph.graph_definition import build_graph
from backend.langgraph.models.state import AgentState
from backend.app.models.schemas import Source

async def run_orchestration(question: str):
    graph = build_graph()
    initial_state = AgentState(question=question)

    compiled = graph.compile()
    final_state = await compiled.invoke(initial_state)

    sources = []
    if final_state.documents:
        sources.append(Source(type="document", identifier="azure-search"))
    if final_state.snowflake_rows:
        sources.append(Source(type="snowflake", identifier="snowflake-db"))
    if final_state.graph_results:
        sources.append(Source(type="graph", identifier="neo4j"))

    return final_state.final_answer, sources
