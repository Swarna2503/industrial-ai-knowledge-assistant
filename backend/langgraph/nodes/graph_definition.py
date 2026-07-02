# langgraph/graph_definition.py
from langgraph.graph import StateGraph

from ..models.state import AgentState
from .supervisor import SupervisorNode
from .retriever_agent import RetrieverAgentNode
from .answer_generator import AnswerGeneratorNode


def build_graph() -> StateGraph:
    graph = StateGraph(AgentState)

    supervisor = SupervisorNode()
    retriever = RetrieverAgentNode()
    answer_gen = AnswerGeneratorNode()

    # Nodes
    graph.add_node("supervisor", supervisor.route)
    graph.add_node("retriever", retriever.run)
    graph.add_node("answer_generator", answer_gen.run)

    # Edges
    graph.set_entry_point("supervisor")
    graph.add_edge("supervisor", "retriever")
    graph.add_edge("retriever", "answer_generator")

    return graph
