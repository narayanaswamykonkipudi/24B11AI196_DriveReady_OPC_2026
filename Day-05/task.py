import os
from typing import Dict, List, TypedDict

try:
    from dotenv import load_dotenv
except ImportError:
    def load_dotenv() -> bool:
        """Provide a no-op when python-dotenv is not installed."""
        return False

try:
    from langchain_core.messages import AIMessage, HumanMessage
    LANGCHAIN_AVAILABLE = True
except ImportError:
    LANGCHAIN_AVAILABLE = False
    AIMessage = None
    HumanMessage = None

try:
    from langchain_groq import ChatGroq
except ImportError:
    ChatGroq = None


KNOWLEDGE_BASE = [
    "registered means the team has submitted the initial registration.",
    "idea_submitted means the team submitted its project idea.",
    "shortlisted means the team passed the first selection stage.",
    "finalist means the team is selected for the final stage.",
    "rejected means the team was not selected.",
    "winner means the team won or received first-place recognition.",
]


class ConversationState(TypedDict):
    """Store a thread identifier and that thread's chat messages."""

    thread_id: str
    messages: List[dict[str, str]]


conversations: Dict[str, ConversationState] = {}


def retrieve_facts(question: str, limit: int = 2) -> List[str]:
    """Return the knowledge-base facts with the most matching words."""
    words = set(question.lower().replace("?", "").split())
    ranked = sorted(
        KNOWLEDGE_BASE,
        key=lambda fact: len(words.intersection(set(fact.lower().split()))),
        reverse=True,
    )
    return ranked[:limit]


def chat(thread_id: str, question: str) -> str:
    """Answer from retrieved facts and append the exchange to its thread."""
    state = conversations.setdefault(
        thread_id,
        {"thread_id": thread_id, "messages": []},
    )
    state["messages"].append({"role": "user", "content": question})

    facts = retrieve_facts(question)
    context = "\n".join(f"- {fact}" for fact in facts)
    answer = f"Knowledge base:\n{context}"

    if ChatGroq is not None:
        load_dotenv()
        if os.getenv("GROQ_API_KEY"):
            model = ChatGroq(model="openai/gpt-oss-20b", temperature=0)
            response = model.invoke(
                f"Answer using this HackTrack context:\n{context}\n\nQuestion: {question}"
            )
            answer = str(response.content)

    state["messages"].append({"role": "assistant", "content": answer})
    return answer


def main() -> None:
    """Demonstrate fact retrieval and separate conversation threads."""
    print(chat("student-1", "What does shortlisted mean?"))
    print("\nThread student-1:")
    print(conversations["student-1"]["messages"])

    print("\nThread student-2:")
    print(chat("student-2", "What does winner mean?"))

    print("\nThread student-1 again:")
    print(chat("student-1", "How is that different from finalist?"))


if __name__ == "__main__":
    main()
