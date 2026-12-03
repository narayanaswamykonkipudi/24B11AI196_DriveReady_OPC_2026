from typing import Any, Callable, Literal, TypedDict

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import interrupt

from hacktrack.integrations import HackathonApplication


class ApprovalState(TypedDict, total=False):
    """State carried by the owner-approval workflow."""

    message: str
    application: dict[str, Any]
    approved: bool
    reply: str


class TeamState(TypedDict, total=False):
    """State shared by the supervisor and specialist roles."""

    message: str
    source: str
    route: str
    application: dict[str, Any]
    approved: bool
    role_reply: str
    reply: str
    supervisor_steps: int


def build_approval_graph(
    extractor: Callable[[str], HackathonApplication],
    save_application: Callable[[dict[str, Any]], str],
):
    """Build a workflow that pauses for owner approval before saving."""

    def extract_node(state: ApprovalState) -> dict[str, dict[str, Any]]:
        """Extract a draft application from the student message."""
        return {"application": extractor(state["message"]).model_dump()}

    def route_after_extraction(state: ApprovalState) -> Literal["approval", "incomplete"]:
        """Skip approval when required hackathon or team details are missing."""
        application = state["application"]
        return (
            "approval"
            if application.get("hackathon", "").strip()
            and application.get("team", "").strip()
            else "incomplete"
        )

    def incomplete_node(state: ApprovalState) -> dict[str, str]:
        """Ask for missing required details without saving a partial record."""
        application = state["application"]
        missing = [
            field
            for field in ("hackathon", "team")
            if not application.get(field, "").strip()
        ]
        return {"reply": f"Please provide the missing details: {', '.join(missing)}."}

    def approval_node(state: ApprovalState) -> dict[str, bool]:
        """Pause and resume with the owner's explicit approval decision."""
        decision = interrupt(
            {
                "application": state["application"],
                "question": "Approve this HackTrack save? Reply yes or no.",
            }
        )
        return {
            "approved": isinstance(decision, str)
            and decision.strip().casefold() == "yes"
        }

    def route_after_approval(state: ApprovalState) -> Literal["save", "reject"]:
        """Route to saving only after an exact yes decision."""
        return "save" if state["approved"] else "reject"

    def save_node(state: ApprovalState) -> dict[str, str]:
        """Save the approved application and return its confirmation."""
        return {"reply": save_application(state["application"])}

    def reject_node(state: ApprovalState) -> dict[str, str]:
        """Return a no-save response when the owner declines."""
        return {"reply": "Not saved. You can submit the record again later."}

    builder = StateGraph(ApprovalState)
    builder.add_node("extract", extract_node)
    builder.add_node("incomplete", incomplete_node)
    builder.add_node("approval", approval_node)
    builder.add_node("save", save_node)
    builder.add_node("reject", reject_node)
    builder.add_edge(START, "extract")
    builder.add_conditional_edges(
        "extract",
        route_after_extraction,
        {"approval": "approval", "incomplete": "incomplete"},
    )
    builder.add_conditional_edges(
        "approval",
        route_after_approval,
        {"save": "save", "reject": "reject"},
    )
    builder.add_edge("incomplete", END)
    builder.add_edge("save", END)
    builder.add_edge("reject", END)
    return builder.compile(checkpointer=InMemorySaver())


def build_team_graph(
    classifier: Callable[[str], str],
    extractor: Callable[[str], HackathonApplication],
    answer_question: Callable[[str], str],
    save_application: Callable[[dict[str, Any]], str],
    max_supervisor_steps: int = 4,
):
    """Build a bounded supervisor graph with specialist roles and approval."""

    def supervisor_node(state: TeamState) -> dict[str, Any]:
        """Dispatch a message or finish after a specialist hands back."""
        steps = state.get("supervisor_steps", 0) + 1
        if steps > max_supervisor_steps:
            return {
                "route": "done",
                "reply": "I could not complete that request. Please try again.",
                "supervisor_steps": steps,
            }
        if "role_reply" in state:
            return {
                "route": "done",
                "reply": state["role_reply"],
                "supervisor_steps": steps,
            }
        route = (
            "application"
            if state.get("source") == "inbox"
            else classifier(state["message"])
        )
        return {"route": route, "supervisor_steps": steps}

    def route_from_supervisor(state: TeamState) -> str:
        """Return the role selected by the supervisor."""
        return state["route"]

    def extraction_role(state: TeamState) -> dict[str, Any]:
        """Extract the application draft and request any missing required fields."""
        application = extractor(state["message"]).model_dump()
        missing = [
            field
            for field in ("hackathon", "team")
            if not application.get(field, "").strip()
        ]
        if missing:
            return {
                "application": application,
                "role_reply": f"Please provide the missing details: {', '.join(missing)}.",
                "route": "supervisor",
            }
        return {"application": application, "route": "approval"}

    def route_after_extraction(state: TeamState) -> str:
        """Send complete drafts for approval and incomplete drafts back to supervisor."""
        return state["route"]

    def support_role(state: TeamState) -> dict[str, str]:
        """Answer a status question and hand the response back to the supervisor."""
        return {
            "role_reply": answer_question(state["message"]),
            "route": "supervisor",
        }

    def fallback_role(state: TeamState) -> dict[str, str]:
        """Give a friendly response for messages outside the specialist roles."""
        return {
            "role_reply": (
                "Hi! I can track hackathons and teams or answer questions "
                "about HackTrack statuses."
            ),
            "route": "supervisor",
        }

    def approval_role(state: TeamState) -> dict[str, bool]:
        """Pause for the owner before allowing the operations role to save."""
        decision = interrupt(
            {
                "application": state["application"],
                "question": "Approve this HackTrack save? Reply yes or no.",
            }
        )
        return {
            "approved": isinstance(decision, str)
            and decision.strip().casefold() == "yes"
        }

    def route_after_approval(state: TeamState) -> Literal["save", "reject"]:
        """Route approved drafts to save and declined drafts to reject."""
        return "save" if state["approved"] else "reject"

    def operations_role(state: TeamState) -> dict[str, str]:
        """Save an approved application and hand the result to the supervisor."""
        return {
            "role_reply": save_application(state["application"]),
            "route": "supervisor",
        }

    def rejection_role(state: TeamState) -> dict[str, str]:
        """Report that the declined application was not saved."""
        return {
            "role_reply": "Not saved. You can submit the record again later.",
            "route": "supervisor",
        }

    builder = StateGraph(TeamState)
    builder.add_node("supervisor", supervisor_node)
    builder.add_node("extraction", extraction_role)
    builder.add_node("support", support_role)
    builder.add_node("fallback", fallback_role)
    builder.add_node("approval", approval_role)
    builder.add_node("operations", operations_role)
    builder.add_node("rejection", rejection_role)
    builder.add_edge(START, "supervisor")
    builder.add_conditional_edges(
        "supervisor",
        route_from_supervisor,
        {
            "application": "extraction",
            "question": "support",
            "fallback": "fallback",
            "done": END,
        },
    )
    builder.add_conditional_edges(
        "extraction",
        route_after_extraction,
        {"approval": "approval", "supervisor": "supervisor"},
    )
    builder.add_edge("support", "supervisor")
    builder.add_edge("fallback", "supervisor")
    builder.add_conditional_edges(
        "approval",
        route_after_approval,
        {"save": "operations", "reject": "rejection"},
    )
    builder.add_edge("operations", "supervisor")
    builder.add_edge("rejection", "supervisor")
    return builder.compile(checkpointer=InMemorySaver())
