from langgraph.graph import StateGraph
from backend.langgraph.models.state import AgentState
from backend.langgraph.nodes.supervisor import SupervisorNode
from backend.langgraph.nodes.retriever_agent import RetrieverAgentNode
from backend.langgraph.nodes.answer_generator import AnswerGeneratorNode

def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("supervisor", SupervisorNode().route)
    graph.add_node("retriever", RetrieverAgentNode().run)
    graph.add_node("answer_generator", AnswerGeneratorNode().run)

    graph.set_entry_point("supervisor")
    graph.add_edge("supervisor", "retriever")
    graph.add_edge("retriever", "answer_generator")

    return graph
