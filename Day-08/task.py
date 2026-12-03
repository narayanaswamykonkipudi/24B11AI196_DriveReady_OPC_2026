import sys
import uuid
from pathlib import Path

from langchain_core.exceptions import OutputParserException
from langgraph.types import Command
from pydantic import ValidationError

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from hacktrack.integrations import (
    create_llm,
    make_classifier,
    make_extractor,
    make_question_answerer,
    save_application,
)
from hacktrack.workflows import build_team_graph


def main() -> None:
    """Run the supervisor team and resume any interrupted approval request."""
    llm = create_llm()
    graph = build_team_graph(
        classifier=make_classifier(llm),
        extractor=make_extractor(llm),
        answer_question=make_question_answerer(llm),
        save_application=save_application,
    )
    print("HackTrack supervisor workflow. Type 'quit' to exit.")

    while True:
        message = input("\nStudent message: ").strip()
        if message.casefold() == "quit":
            break
        if not message:
            continue

        config = {"configurable": {"thread_id": str(uuid.uuid4())}}
        try:
            result = graph.invoke({"message": message}, config)
        except (OutputParserException, ValidationError) as error:
            print(f"HackTrack: Could not process that message: {error}")
            continue

        if "__interrupt__" in result:
            approval = result["__interrupt__"][0].value
            print("Owner review:", approval["application"])
            decision = input("Approve this save? yes/no: ").strip()
            result = graph.invoke(Command(resume=decision), config)

        print("HackTrack:", result.get("reply", "Workflow finished without a reply."))


if __name__ == "__main__":
    main()
