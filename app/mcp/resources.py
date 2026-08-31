SYSTEM_RESOURCE = {
    "name": "system_capabilities",
    "description": "Available AgentOps capabilities",
    "content": {
        "agents": [
            "planner",
            "researcher",
            "analyst",
            "action"
        ],
        "tools": [
            "web_search",
            "calculator",
            "generate_report",
            "send_message"
        ],
        "security": [
            "permission checking",
            "human approval"
        ]
    }
}


def get_system_resource():

    return SYSTEM_RESOURCE