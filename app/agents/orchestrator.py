def select_tool(task: str) -> str:
    """
    Select the most appropriate tool for a task.
    """

    task_lower = task.lower().strip()

    # Calculator is selected only when the task
    # clearly requests a mathematical calculation.
    calculation_keywords = [
        "calculate",
        "compute",
        "mathematical",
        "percentage",
        "multiply",
        "divide",
        "addition",
        "subtraction",
    ]

    if any(
        keyword in task_lower
        for keyword in calculation_keywords
    ):
        return "calculator"

    # Default tool for research-related tasks.
    return "web_search"