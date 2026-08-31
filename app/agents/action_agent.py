from app.state import AgentState


def action_agent(
    state: AgentState
) -> AgentState:

    analysis = state.get(
        "analysis",
        ""
    )

    if not analysis:

        return {
            "final_answer": (
                "The research was completed, "
                "but no analysis was generated."
            ),
            "status": "completed",
        }

    final_answer = f"""
Research completed successfully.

Final Analysis
--------------

{analysis}
"""

    return {
        "final_answer": final_answer.strip(),
        "status": "completed",
    }