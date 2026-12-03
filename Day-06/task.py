from typing import List, Literal, TypedDict


try:
    from langgraph.graph import END, START, StateGraph
    LANGGRAPH_AVAILABLE = True
except ImportError:
    LANGGRAPH_AVAILABLE = False


SUPPORTED_STATUSES = (
    "registered",
    "idea_submitted",
    "shortlisted",
    "finalist",
    "rejected",
    "winner",
)


class HackTrackState(TypedDict, total=False):
    """Fields passed between the workflow's routing and response nodes."""

    message: str
    route: Literal["save", "status", "knowledge"]
    answer: str
    history: List[str]


def route_message(state: HackTrackState) -> dict:
    """Choose a workflow route based on the request text."""
    message = state["message"].lower()
    if "track" in message or "save" in message or "register" in message:
        route = "save"
    elif "status" in message or "deadline" in message:
        route = "status"
    else:
        route = "knowledge"
    return {"route": route}


def save_node(state: HackTrackState) -> dict:
    """Return the save-route response and record that route in history."""
    return {
        "answer": "The save node can store a HackTrack record using hackathon + team.",
        "history": state.get("history", []) + ["save"],
    }


def status_node(state: HackTrackState) -> dict:
    """Return the supported statuses and record the status route."""
    return {
        "answer": "Supported statuses: " + ", ".join(SUPPORTED_STATUSES),
        "history": state.get("history", []) + ["status"],
    }


def knowledge_node(state: HackTrackState) -> dict:
    """Return the knowledge-route response and record that route."""
    return {
        "answer": "The knowledge node can answer from the HackTrack knowledge base.",
        "history": state.get("history", []) + ["knowledge"],
    }


def route_by_action(state: HackTrackState) -> str:
    """Return the route selected by the routing node."""
    return state["route"]


def build_graph():
    """Compile the LangGraph workflow when LangGraph is installed."""
    if not LANGGRAPH_AVAILABLE:
        return None

    builder = StateGraph(HackTrackState)
    builder.add_node("route", route_message)
    builder.add_node("save", save_node)
    builder.add_node("status", status_node)
    builder.add_node("knowledge", knowledge_node)

    builder.add_edge(START, "route")
    builder.add_conditional_edges(
        "route",
        route_by_action,
        {
            "save": "save",
            "status": "status",
            "knowledge": "knowledge",
        },
    )
    builder.add_edge("save", END)
    builder.add_edge("status", END)
    builder.add_edge("knowledge", END)
    return builder.compile()


def run_fallback(message: str) -> HackTrackState:
    """Run the same route and response steps without LangGraph."""
    state: HackTrackState = {"message": message, "history": []}
    state.update(route_message(state))

    if state["route"] == "save":
        state.update(save_node(state))
    elif state["route"] == "status":
        state.update(status_node(state))
    else:
        state.update(knowledge_node(state))
    return state


def main() -> None:
    """Run three HackTrack requests through the available workflow."""
    graph = build_graph()
    messages = [
        "Track Team Alpha for Hackathon 2026.",
        "What is my hackathon status?",
        "Explain the finalist status.",
    ]

    for message in messages:
        result = graph.invoke({"message": message, "history": []}) if graph else run_fallback(message)
        print(f"Input: {message}")
        print(f"Route: {result['route']}")
        print(f"Answer: {result['answer']}")


if __name__ == "__main__":
    main()
