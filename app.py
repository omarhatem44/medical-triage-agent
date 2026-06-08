import json
from unittest import result
import gradio as gr

from graph import graph


def run_triage(symptoms):

    if not symptoms.strip():

        return json.dumps(
            {
                "error":
                "Please enter symptoms."
            },
            indent=4
        )

    result = graph.invoke({

        "symptoms":
        symptoms,

        "confidence":
        0,

        "diagnosis":
        [],

        "clarification_question":
        "",

        "recommendations":
        [],

        "red_flags":
        [],

        "report":
        {}
    })
   

    return result["report"]


with gr.Blocks(
    title="Medical Triage Agent"
) as demo:

    gr.Markdown(
        """
        # Medical Triage Agent

        Enter symptoms below.

        Example:

        fever, cough, headache

        chest pain, shortness of breath
        """
    )

    symptoms_box = gr.Textbox(
        lines=5,
        label="Patient Symptoms"
    )

    analyze_btn = gr.Button(
        "Analyze"
    )

    output_box = gr.JSON(label="Medical Report")

    analyze_btn.click(
        fn=run_triage,
        inputs=symptoms_box,
        outputs=output_box
    )

demo.launch()