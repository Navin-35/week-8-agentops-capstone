from app.state import AgentState

from app.security.permissions import (
    get_tool_permission,
    Permission,
)

from app.security.authorization import (
    authorization_manager,
)

from app.security.approval import (
    request_human_approval,
)

from app.mcp.tools import (
    generate_report_tool,
    send_message_tool,
)


def action_agent(
    state: AgentState
) -> AgentState:

    analysis = state.get(
        "analysis",
        ""
    )

    if not analysis:

        return {
            "final_answer": (
                "No analysis was available."
            ),
            "status": "completed",
        }


    # ----------------------------------
    # Safe report generation
    # ----------------------------------

    report_permission = (
        authorization_manager.check(
            "generate_report"
        )
    )


    if report_permission["allowed"]:

        report_result = generate_report_tool(
            "AgentOps Research Report",
            analysis
        )


    # ----------------------------------
    # Sensitive action
    # ----------------------------------

    tool_name = "send_message"

    permission = get_tool_permission(
        tool_name
    )


    if permission == Permission.SENSITIVE:

        approval = request_human_approval(
            action="Send research summary",
            details=analysis
        )


        if approval:

            result = send_message_tool(
                analysis
            )

            action_status = (
                "Human approved the sensitive "
                "action. The action was simulated "
                "successfully."
            )

        else:

            action_status = (
                "Human rejected the sensitive "
                "action. No external action was performed."
            )

    else:

        action_status = (
            "No approval was required."
        )


    final_answer = f"""
Research completed successfully.

Analysis
--------

{analysis}

Action Status
-------------

{action_status}
"""


    return {
        "final_answer": final_answer.strip(),
        "status": "completed",
    }