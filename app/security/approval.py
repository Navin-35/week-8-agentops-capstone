def request_human_approval(
    action: str,
    details: str
) -> bool:

    print("\n")
    print("=" * 70)
    print("⚠️ HUMAN APPROVAL REQUIRED")
    print("=" * 70)

    print(f"\nAction: {action}")

    print(f"\nDetails:\n{details}")

    print("\n")

    answer = input(
        "Approve this action? (yes/no): "
    )

    return answer.strip().lower() in {
        "yes",
        "y"
    }