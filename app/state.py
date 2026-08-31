from typing import TypedDict


class AgentState(TypedDict, total=False):

    user_request: str

    plan: list[str]

    current_task: str

    research_results: list[dict]

    analysis: str

    final_answer: str

    memory: list[dict]

    errors: list[str]

    retry_count: int

    status: str

    approval_required: bool

    approval_status: str