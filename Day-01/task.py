import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq


SYSTEM_PROMPT = """You are HackTrack, a friendly assistant that helps students
track hackathons, teams, deadlines and statuses. The supported statuses are
registered, idea_submitted, shortlisted, finalist, rejected and winner.
Answer clearly and do not invent hackathon details."""

QUESTIONS = [
    "What does the finalist status mean?",
    "Which statuses can HackTrack track?",
]


def main() -> None:
    """Load credentials, ask the demo questions, and print model responses."""
    load_dotenv()
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise SystemExit("Set GROQ_API_KEY in the root .env file before running.")

    model = ChatGroq(
        model="openai/gpt-oss-20b",
        groq_api_key=api_key,
        temperature=0,
    )

    for question in QUESTIONS:
        response = model.invoke(
            [
                ("system", SYSTEM_PROMPT),
                ("human", question),
            ]
        )
        print("Student:", question)
        print("HackTrack:", response.content)
        print("Tokens:", response.usage_metadata, "\n")


if __name__ == "__main__":
    main()
