def calculator(expression: str):

    allowed_characters = (
        "0123456789+-*/(). "
    )

    if not expression:

        raise ValueError(
            "Expression cannot be empty."
        )


    if any(
        char not in allowed_characters
        for char in expression
    ):

        raise ValueError(
            "Expression contains unsupported characters."
        )


    try:

        result = eval(
            expression,
            {
                "__builtins__": {}
            },
            {}
        )

        return result

    except Exception as e:

        raise ValueError(
            f"Invalid mathematical expression: {e}"
        )