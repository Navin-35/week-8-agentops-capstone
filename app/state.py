from typing import TypedDict


class AgentState(TypedDict, total=False):

    user_request: str

    plan: list[str]

    current_task: str

    research_results: list[str]

    final_answer: str

    errors: list[str]