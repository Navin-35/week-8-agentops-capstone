from langchain_google_genai import ChatGoogleGenerativeAI

from app.config import GEMINI_API_KEY
from app.state import AgentState
from app.logger import logger

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=GEMINI_API_KEY,
    temperature=0,
)


def planner_agent(state: AgentState) -> AgentState:

    user_request = state["user_request"]

    prompt = f"""
You are a planning agent.

Break the user's request into a small number
of clear, actionable tasks.

User request:
{user_request}

Return only the tasks.

Format:

1. Task
2. Task
3. Task
"""

    response = llm.invoke(prompt)

    lines = response.content.strip().splitlines()

    plan = []

    for line in lines:

        line = line.strip()

        if not line:
            continue

        cleaned = line.lstrip("0123456789.- ")

        if cleaned:
            plan.append(cleaned)
            
    logger.info(
    "Planner created %d tasks",
    len(plan)
    )
    return {
        "plan": plan
    }