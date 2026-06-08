from graph import graph

png_graph = graph.get_graph().draw_mermaid_png()

with open(
    "workflow.png",
    "wb"
) as f:

    f.write(png_graph)

print("workflow.png created")