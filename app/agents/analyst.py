from langchain_google_genai import ChatGoogleGenerativeAI

from app.config import GEMINI_API_KEY
from app.state import AgentState


llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=GEMINI_API_KEY,
    temperature=0.2,
)


def analyst_agent(
    state: AgentState
) -> AgentState:

    research_results = state.get(
        "research_results",
        []
    )

    user_request = state.get(
        "user_request",
        ""
    )

    if not research_results:

        return {
            "analysis": (
                "No research information was "
                "available for analysis."
            )
        }

    formatted_results = []

    for result in research_results:

        formatted_results.append(
            f"""
Title: {result.get("title", "")}

URL: {result.get("url", "")}

Information:
{result.get("snippet", "")}
"""
        )

    context = "\n".join(
        formatted_results
    )

    prompt = f"""
You are the Analyst Agent in a
multi-agent research system.

USER REQUEST:
{user_request}

RESEARCH RESULTS:
{context}

Analyze the research results.

Provide:

1. Key findings
2. Important concepts
3. Useful comparisons
4. Practical conclusion

Use only the information provided
in the research results.

Do not invent facts.

Return a professional analysis.
"""

    response = llm.invoke(prompt)

    analysis = response.content.strip()

    return {
        "analysis": analysis
    }