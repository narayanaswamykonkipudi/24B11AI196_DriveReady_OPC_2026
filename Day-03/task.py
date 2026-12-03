import csv
import os
from pathlib import Path
from typing import Callable

try:
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_groq import ChatGroq

    LANGCHAIN_AVAILABLE = True
except ImportError:
    LANGCHAIN_AVAILABLE = False

try:
    from dotenv import load_dotenv
except ImportError:
    def load_dotenv() -> bool:
        """Provide a no-op when python-dotenv is not installed."""
        return False


SYSTEM_PROMPT = (
    "You are HackTrack, a friendly assistant for hackathon applications. "
    "Use one of these statuses: registered, idea_submitted, shortlisted, "
    "finalist, rejected, winner."
)


def build_chain(model_name: str = "openai/gpt-oss-20b"):
    """Build the HackTrack prompt and Groq model chain when configured."""
    if not LANGCHAIN_AVAILABLE:
        return None

    load_dotenv()
    if not os.getenv("GROQ_API_KEY"):
        return None

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", SYSTEM_PROMPT),
            ("human", "{question}"),
        ]
    )
    try:
        model = ChatGroq(model=model_name, temperature=0)
        return prompt | model
    except Exception as error:
        print(f"Could not create the Groq model: {error}")
        return None


def run_prompt_test(
    question: str,
    responder: Callable[[str], str] | None = None,
) -> str:
    """Answer one test question with an injected or configured responder."""
    if responder is not None:
        return responder(question)

    chain = build_chain()
    if chain is None:
        return "LangChain or GROQ_API_KEY is not configured."
    return str(chain.invoke({"question": question}).content)


def run_csv_tests(csv_path: str = "prompts.csv") -> None:
    """Run the questions in a CSV file when the file is available."""
    path = Path(csv_path)
    if not path.exists():
        print(f"Prompt test file not found: {csv_path}")
        return

    with path.open("r", encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            question = row.get("question", "")
            print(f"Question: {question}")
            print(f"Result: {run_prompt_test(question)}")


def main() -> None:
    """Run example prompts and any available CSV prompt tests."""
    questions = [
        "What does the finalist status mean?",
        "Track Team Alpha for Hackathon 2026.",
        "Which hackathon statuses are supported?",
    ]

    for question in questions:
        print(f"Question: {question}")
        print(f"Result: {run_prompt_test(question)}")

    run_csv_tests()


if __name__ == "__main__":
    main()
