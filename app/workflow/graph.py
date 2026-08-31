from langgraph.graph import StateGraph, START, END

from app.state import AgentState
from app.agents.planner import planner_agent
from app.agents.researcher import researcher_agent


def build_graph():

    graph = StateGraph(AgentState)

    graph.add_node(
        "planner",
        planner_agent
    )

    graph.add_node(
        "researcher",
        researcher_agent
    )

    graph.add_edge(
        START,
        "planner"
    )

    graph.add_edge(
        "planner",
        "researcher"
    )

    graph.add_edge(
        "researcher",
        END
    )

    return graph.compile()