from app.state import AgentState
from app.tools.web_search import web_search
from app.tools.calculator import calculator
from app.agents.orchestrator import select_tool


def researcher_agent(state: AgentState) -> AgentState:

    plan = state.get("plan", [])

    research_results = state.get(
        "research_results",
        []
    )

    errors = state.get(
        "errors",
        []
    )

    for task in plan:

        state["current_task"] = task

        tool = select_tool(task)

        try:

            # --------------------------------
            # Calculator
            # --------------------------------

            if tool == "calculator":

                # Calculator tasks should contain
                # an actual mathematical expression.
                #
                # For natural-language calculation
                # requests, don't attempt eval().
                if not any(
                    char.isdigit()
                    for char in task
                ):
                    raise ValueError(
                        "Calculation task does not contain "
                        "a mathematical expression."
                    )

                result = calculator(task)

                research_results.append(
                    {
                        "task": task,
                        "title": "Calculation",
                        "url": "",
                        "snippet": str(result),
                    }
                )

            # --------------------------------
            # Web Search
            # --------------------------------

            else:

                results = web_search(
                    task,
                    max_results=3
                )

                if not results:

                    raise RuntimeError(
                        f"No search results found for: {task}"
                    )

                for result in results:

                    research_results.append(
                        {
                            "task": task,
                            "title": result.get(
                                "title",
                                ""
                            ),
                            "url": result.get(
                                "url",
                                ""
                            ),
                            "snippet": result.get(
                                "snippet",
                                ""
                            ),
                        }
                    )

        except Exception as e:

            errors.append(
                f"Task failed: {task} | {e}"
            )

    return {
        "research_results": research_results,
        "errors": errors,
    }