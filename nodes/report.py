from tools.red_flags import RED_FLAGS


def report_node(state):

    symptoms = state["symptoms"].lower()

    detected_flags = []

    for flag in RED_FLAGS:

        if flag.lower() in symptoms:

            detected_flags.append(flag)

    urgency = "Normal"

    if detected_flags:

        urgency = "URGENT"

    report = {

        "symptoms":
        state["symptoms"],

        "confidence":
        state.get(
            "confidence",
            0
        ),

        "possible_conditions":
        state.get(
            "diagnosis",
            []
        ),

        "recommendations":
        state.get(
            "recommendations",
            []
        ),

        "red_flags":
        detected_flags,

        "urgency":
        urgency,

        "clarification":
        state.get(
            "clarification_question",
            ""
        )
    }

    return {
        "report": report
    }