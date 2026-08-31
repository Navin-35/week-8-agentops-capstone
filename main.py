from app.workflow.graph import build_graph


def main():

    request = input(
        "\nWhat would you like the agent to research?\n> "
    )

    graph = build_graph()

    initial_state = {
        "user_request": request,
        "plan": [],
        "research_results": [],
        "errors": [],
    }

    final_state = graph.invoke(
        initial_state
    )

    print("\n" + "=" * 70)

    print("PLAN")

    print("=" * 70)

    for index, task in enumerate(
        final_state.get("plan", []),
        start=1
    ):

        print(f"{index}. {task}")


    print("\n" + "=" * 70)

    print("RESEARCH RESULTS")

    print("=" * 70)

    for result in final_state.get(
        "research_results",
        []
    ):

        print("\nTask:")
        print(result["task"])

        print("\nTitle:")
        print(result["title"])

        print("\nURL:")
        print(result["url"])

        print("\nSummary:")
        print(result["snippet"])

        print("-" * 70)


    errors = final_state.get(
        "errors",
        []
    )

    if errors:

        print("\nERRORS")

        for error in errors:

            print("-", error)


if __name__ == "__main__":
    main()