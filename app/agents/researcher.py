from app.state import AgentState
from app.tools.web_search import web_search


def researcher_agent(state: AgentState) -> AgentState:

    plan = state.get("plan", [])

    if not plan:

        return {
            "research_results": []
        }

    research_results = []

    for task in plan:

        try:

            results = web_search(
                task,
                max_results=3
            )

            for result in results:

                research_results.append(
                    {
                        "task": task,
                        "title": result["title"],
                        "url": result["url"],
                        "snippet": result["snippet"],
                    }
                )

        except Exception as e:

            errors = state.get("errors", [])

            errors.append(str(e))

            return {
                "research_results": research_results,
                "errors": errors,
            }

    return {
        "research_results": research_results
    }