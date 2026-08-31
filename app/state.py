from typing import TypedDict


class AgentState(TypedDict, total=False):

    # Original user request
    user_request: str

    # Planner output
    plan: list[str]

    # Current task being processed
    current_task: str

    # Research information
    research_results: list[dict]

    # Analyst output
    analysis: str

    # Final response
    final_answer: str

    # Memory
    memory: list[dict]

    # Errors
    errors: list[str]

    # Retry information
    retry_count: int

    # Workflow status
    status: str