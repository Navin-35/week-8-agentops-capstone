from app.workflow.graph import build_graph
from app.memory import memory


def main():

    print("=" * 70)

    print(
        "AgentOps - Multi-Agent Research System"
    )

    print("=" * 70)


    user_request = input(
        "\nWhat would you like the agent to research?\n> "
    )


    if not user_request.strip():

        print(
            "\nRequest cannot be empty."
        )

        return


    graph = build_graph()


    initial_state = {

        "user_request": user_request,

        "plan": [],

        "current_task": "",

        "research_results": [],

        "analysis": "",

        "final_answer": "",

        "memory": memory.get_recent(),

        "errors": [],

        "retry_count": 0,

        "status": "started",
    }


    print("\n🤖 Running AgentOps...\n")


    final_state = graph.invoke(
        initial_state
    )


    # ----------------------------------
    # PLAN
    # ----------------------------------

    print("=" * 70)

    print("PLAN")

    print("=" * 70)


    for index, task in enumerate(
        final_state.get("plan", []),
        start=1
    ):

        print(
            f"{index}. {task}"
        )


    # ----------------------------------
    # RESEARCH
    # ----------------------------------

    print("\n" + "=" * 70)

    print("RESEARCH")

    print("=" * 70)


    for result in final_state.get(
        "research_results",
        []
    ):

        print(
            f"\nTask: {result.get('task', '')}"
        )

        print(
            f"Title: {result.get('title', '')}"
        )

        print(
            f"URL: {result.get('url', '')}"
        )

        print(
            f"Information: {result.get('snippet', '')}"
        )

        print("-" * 70)


    # ----------------------------------
    # ANALYSIS
    # ----------------------------------

    print("\n" + "=" * 70)

    print("ANALYSIS")

    print("=" * 70)

    print(
        final_state.get(
            "analysis",
            "No analysis available."
        )
    )


    # ----------------------------------
    # FINAL ANSWER
    # ----------------------------------

    print("\n" + "=" * 70)

    print("FINAL ANSWER")

    print("=" * 70)

    print(
        final_state.get(
            "final_answer",
            "No final answer available."
        )
    )


    # ----------------------------------
    # ERRORS
    # ----------------------------------

    errors = final_state.get(
        "errors",
        []
    )


    if errors:

        print("\n" + "=" * 70)

        print("RECOVERED ERRORS")

        print("=" * 70)


        for error in errors:

            print(
                f"- {error}"
            )


    # ----------------------------------
    # MEMORY
    # ----------------------------------

    memory.add_interaction(
        user_request,
        final_state.get(
            "final_answer",
            ""
        )
    )


if __name__ == "__main__":

    main()