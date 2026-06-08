from tools.llm import llm

from prompts.analyze_prompt import (
    ANALYZE_PROMPT
)

from schemas.analysis import (
    AnalysisResponse
)


def analyze_node(state):

    symptoms = state["symptoms"]

    try:

        structured_llm = (
            llm.with_structured_output(
                AnalysisResponse
            )
        )

        result = structured_llm.invoke(
            ANALYZE_PROMPT.format(
                symptoms=symptoms
            )
        )

        return {
            "confidence":
            result.confidence
        }

    except Exception as e:

        print(
            f"Analysis Error: {e}"
        )

        return {
            "confidence": 0.5
        }