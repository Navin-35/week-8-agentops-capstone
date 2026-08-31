from fastapi import APIRouter
from pydantic import BaseModel

from app.workflow.graph import build_graph
from app.memory import memory


router = APIRouter()


class ResearchRequest(BaseModel):

    request: str


@router.post("/research")
def research(
    data: ResearchRequest
):

    graph = build_graph()


    initial_state = {

        "user_request": data.request,

        "plan": [],

        "research_results": [],

        "analysis": "",

        "final_answer": "",

        "memory": memory.get_recent(),

        "errors": [],

        "retry_count": 0,

        "status": "started",
    }


    result = graph.invoke(
        initial_state
    )


    final_answer = result.get(
        "final_answer",
        ""
    )


    memory.add_interaction(
        data.request,
        final_answer
    )


    return {
        "status": result.get(
            "status",
            "completed"
        ),
        "plan": result.get(
            "plan",
            []
        ),
        "analysis": result.get(
            "analysis",
            ""
        ),
        "final_answer": final_answer,
        "errors": result.get(
            "errors",
            []
        ),
    }