from tools.retriever import (
    retrieve_medical_context
)


def retrieve_node(state):

    symptoms = state["symptoms"]

    context = (
        retrieve_medical_context(
            symptoms
        )
    )

    print(
        "\nRETRIEVAL NODE EXECUTED"
    )

    return {
        "medical_context":
        context
    }