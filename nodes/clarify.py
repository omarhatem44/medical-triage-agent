def clarification_node(state):

    symptoms = state["symptoms"]

    question = f"""
Additional information is needed.

Please answer:

1. How long have you had these symptoms?
2. What is your age?
3. Do you have any chronic diseases?
4. Are symptoms getting worse?
"""

    return {
        "clarification_question":
        question
    }