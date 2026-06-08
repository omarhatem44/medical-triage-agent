from tools.llm import llm

from prompts.diagnosis_prompt import (
    DIAGNOSIS_PROMPT
)

from schemas.diagnosis import (
    DiagnosisResponse
)

from tools.retriever import (
    retrieve_medical_context
)


def diagnose_node(state):

    symptoms = state["symptoms"]

    medical_context = (
        retrieve_medical_context(
            symptoms
        )
    )

    try:

        print("\nMEDICAL CONTEXT:")
        print(
            medical_context[:500]
        )

        structured_llm = (
            llm.with_structured_output(
                DiagnosisResponse
            )
        )

        result = structured_llm.invoke(
            DIAGNOSIS_PROMPT.format(
                symptoms=symptoms,
                context=medical_context
            )
        )

        return {

            "diagnosis":
            result.conditions,

            "recommendations":
            result.recommendations
        }

    except Exception as e:

        print(
            f"Diagnosis Error: {e}"
        )

        return {

            "diagnosis": [
                "Unable to determine condition"
            ],

            "recommendations": [
                "Consult a healthcare professional"
            ]
        }