from app.workflow.graph import build_graph
from app.memory import memory
from app.logger import logger


def print_section(title: str):
    """Print a formatted section heading."""

    print("\n")
    print("=" * 70)
    print(title)
    print("=" * 70)


def main():
    """Run the AgentOps terminal application."""

    # --------------------------------------------------
    # APPLICATION HEADER
    # --------------------------------------------------

    print_section(
        "AgentOps - Multi-Agent AI Research System"
    )

    print(
        "\nPlanning • Research • Analysis • "
        "Memory • MCP • Human Approval"
    )


    # --------------------------------------------------
    # GET USER REQUEST
    # --------------------------------------------------

    user_request = input(
        "\nWhat would you like the agent to research?\n> "
    ).strip()


    # --------------------------------------------------
    # INPUT VALIDATION
    # --------------------------------------------------

    if not user_request:

        print(
            "\n❌ Request cannot be empty."
        )

        return


    # --------------------------------------------------
    # LOG REQUEST
    # --------------------------------------------------

    logger.info(
        "Received user request: %s",
        user_request
    )


    # --------------------------------------------------
    # BUILD LANGGRAPH WORKFLOW
    # --------------------------------------------------

    graph = build_graph()


    # --------------------------------------------------
    # INITIAL AGENT STATE
    # --------------------------------------------------

    initial_state = {

        "user_request": user_request,

        "plan": [],

        "current_task": "",

        "research_results": [],

        "analysis": "",

        "final_answer": "",

        "memory": memory.get_recent(
            limit=5
        ),

        "errors": [],

        "retry_count": 0,

        "status": "started",

        "approval_required": False,

        "approval_status": "",
    }


    # --------------------------------------------------
    # RUN AGENT WORKFLOW
    # --------------------------------------------------

    print(
        "\n🤖 AgentOps is processing your request..."
    )

    print(
        "Please wait while the agents work.\n"
    )


    try:

        final_state = graph.invoke(
            initial_state
        )


        logger.info(
            "Agent workflow completed successfully."
        )


    except Exception as e:

        logger.exception(
            "Agent workflow failed."
        )


        print_section(
            "SYSTEM ERROR"
        )

        print(
            "❌ The agent workflow encountered "
            "an unexpected error."
        )

        print(
            f"\nError: {e}"
        )

        return


    # --------------------------------------------------
    # DISPLAY STATUS
    # --------------------------------------------------

    print_section(
        "WORKFLOW STATUS"
    )


    status = final_state.get(
        "status",
        "unknown"
    )


    print(
        f"Status: {status}"
    )


    # --------------------------------------------------
    # DISPLAY PLAN
    # --------------------------------------------------

    print_section(
        "PLAN"
    )


    plan = final_state.get(
        "plan",
        []
    )


    if not plan:

        print(
            "No plan was generated."
        )

    else:

        for index, task in enumerate(
            plan,
            start=1
        ):

            print(
                f"{index}. {task}"
            )


    # --------------------------------------------------
    # DISPLAY RESEARCH RESULTS
    # --------------------------------------------------

    print_section(
        "RESEARCH RESULTS"
    )


    research_results = final_state.get(
        "research_results",
        []
    )


    if not research_results:

        print(
            "No research results were found."
        )

    else:

        for index, result in enumerate(
            research_results,
            start=1
        ):

            print(
                f"\n[{index}]"
            )

            print(
                f"Task: "
                f"{result.get('task', '')}"
            )

            print(
                f"Title: "
                f"{result.get('title', '')}"
            )


            url = result.get(
                "url",
                ""
            )


            if url:

                print(
                    f"URL: {url}"
                )


            print(
                "\nInformation:"
            )

            print(
                result.get(
                    "snippet",
                    ""
                )
            )

            print(
                "-" * 70
            )


    # --------------------------------------------------
    # DISPLAY ANALYSIS
    # --------------------------------------------------

    print_section(
        "ANALYSIS"
    )


    analysis = final_state.get(
        "analysis",
        ""
    )


    if analysis:

        print(
            analysis
        )

    else:

        print(
            "No analysis was generated."
        )


    # --------------------------------------------------
    # DISPLAY FINAL ANSWER
    # --------------------------------------------------

    print_section(
        "FINAL ANSWER"
    )


    final_answer = final_state.get(
        "final_answer",
        ""
    )


    if final_answer:

        print(
            final_answer
        )

    else:

        print(
            "No final answer was generated."
        )


    # --------------------------------------------------
    # DISPLAY ERRORS
    # --------------------------------------------------

    errors = final_state.get(
        "errors",
        []
    )


    if errors:

        print_section(
            "WORKFLOW ERRORS"
        )


        for error in errors:

            print(
                f"⚠️ {error}"
            )


    # --------------------------------------------------
    # DISPLAY APPROVAL STATUS
    # --------------------------------------------------

    approval_status = final_state.get(
        "approval_status",
        ""
    )


    if approval_status:

        print_section(
            "APPROVAL STATUS"
        )

        print(
            approval_status
        )


    # --------------------------------------------------
    # SAVE TO MEMORY
    # --------------------------------------------------

    memory.add_interaction(
        user_request,
        final_answer
    )


    logger.info(
        "Interaction saved to persistent memory."
    )


    print(
        "\n✓ Interaction saved to memory."
    )

    print(
        "\nAgentOps task completed."
    )


# ------------------------------------------------------
# APPLICATION ENTRY POINT
# ------------------------------------------------------

if __name__ == "__main__":

    main()