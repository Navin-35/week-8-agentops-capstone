from langgraph.graph import (
    StateGraph,
    START,
    END,
)

from app.state import AgentState

from app.agents.planner import planner_agent
from app.agents.researcher import researcher_agent
from app.agents.analyst import analyst_agent
from app.agents.action_agent import action_agent


def planner_node(
    state: AgentState
) -> AgentState:

    return planner_agent(state)


def researcher_node(
    state: AgentState
) -> AgentState:

    return researcher_agent(state)


def analyst_node(
    state: AgentState
) -> AgentState:

    return analyst_agent(state)


def action_node(
    state: AgentState
) -> AgentState:

    return action_agent(state)


def route_after_research(
    state: AgentState
) -> str:

    errors = state.get(
        "errors",
        []
    )

    if errors:

        return "analyst"

    return "analyst"


def build_graph():

    graph = StateGraph(
        AgentState
    )

    # -----------------------------
    # Nodes
    # -----------------------------

    graph.add_node(
        "planner",
        planner_node
    )

    graph.add_node(
        "researcher",
        researcher_node
    )

    graph.add_node(
        "analyst",
        analyst_node
    )

    graph.add_node(
        "action",
        action_node
    )

    # -----------------------------
    # Start
    # -----------------------------

    graph.add_edge(
        START,
        "planner"
    )

    # -----------------------------
    # Planner → Researcher
    # -----------------------------

    graph.add_edge(
        "planner",
        "researcher"
    )

    # -----------------------------
    # Researcher → Analyst
    # -----------------------------

    graph.add_conditional_edges(
        "researcher",
        route_after_research,
        {
            "analyst": "analyst"
        }
    )

    # -----------------------------
    # Analyst → Action
    # -----------------------------

    graph.add_edge(
        "analyst",
        "action"
    )

    # -----------------------------
    # Action → End
    # -----------------------------

    graph.add_edge(
        "action",
        END
    )

    return graph.compile()