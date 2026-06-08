from langgraph.graph import StateGraph
from langgraph.graph import END

from state import AgentState

from nodes.analyze import analyze_node
from nodes.retrieve import retrieve_node
from nodes.diagnose import diagnose_node
from nodes.clarify import clarification_node
from nodes.report import report_node


def route_after_analysis(state):

    confidence = state.get(
        "confidence",
        0
    )

    if confidence >= 0.7:
        return "retrieve"

    return "clarify"


builder = StateGraph(
    AgentState
)

# Nodes

builder.add_node(
    "analyze",
    analyze_node
)

builder.add_node(
    "retrieve",
    retrieve_node
)

builder.add_node(
    "diagnose",
    diagnose_node
)

builder.add_node(
    "clarify",
    clarification_node
)

builder.add_node(
    "report",
    report_node
)

# Entry Point

builder.set_entry_point(
    "analyze"
)

# Conditional Routing

builder.add_conditional_edges(
    "analyze",
    route_after_analysis,
    {
        "retrieve": "retrieve",
        "clarify": "clarify"
    }
)

# RAG Path

builder.add_edge(
    "retrieve",
    "diagnose"
)

builder.add_edge(
    "diagnose",
    "report"
)

# Clarification Path

builder.add_edge(
    "clarify",
    "report"
)

# End

builder.add_edge(
    "report",
    END
)

graph = builder.compile()

# Generate workflow image

try:

    png_graph = graph.get_graph().draw_mermaid_png()

    with open(
        "workflow.png",
        "wb"
    ) as f:

        f.write(
            png_graph
        )

    print(
        "workflow.png generated successfully"
    )

except Exception as e:

    print(
        f"Failed to generate workflow image: {e}"
    )