# save_graph.py
from agents.graph_builder import build_graph
import os

# Create diagrams directory if it doesn't exist
os.makedirs("diagrams", exist_ok=True)

app = build_graph()

try:
    # Generates a PNG of the LangGraph workflow
    png_data = app.get_graph().draw_mermaid_png()
    with open("diagrams/state_machine.png", "wb") as f:
        f.write(png_data)
    print("✅ Success: Diagrams saved to diagrams/state_machine.png")
except Exception as e:
    print(f"Could not generate PNG: {e}")
    print("Alternative: Use app.get_graph().print_ascii() to see the flow.")