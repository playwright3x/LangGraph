from langgraph.graph import StateGraph, START, END

from state import ChatState

from nodes.classifier import classifier
from nodes.billing import billing
from nodes.general import general

graph = StateGraph(ChatState)

# Add nodes
graph.add_node("classifier", classifier)
graph.add_node("billing", billing)
graph.add_node("general", general)

# Start
graph.add_edge(START, "classifier")

# Router
def route(state):
    if state["category"] == "billing":
        return "billing"
    return "general"

graph.add_conditional_edges(
    "classifier",
    route
)

graph.add_edge("billing", END)
graph.add_edge("general", END)

app = graph.compile()