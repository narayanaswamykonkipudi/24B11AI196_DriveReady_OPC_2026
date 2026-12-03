import sys
import uuid
from pathlib import Path

from langchain_core.exceptions import OutputParserException
from langgraph.types import Command
from pydantic import ValidationError

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from hacktrack.integrations import create_llm, make_extractor, save_application
from hacktrack.workflows import build_approval_graph


def main() -> None:
    """Run the HackTrack workflow and resume each request after owner review."""
    llm = create_llm()
    graph = build_approval_graph(
        extractor=make_extractor(llm),
        save_application=save_application,
    )
    print("HackTrack approval workflow. Type 'quit' to exit.")

    while True:
        message = input("\nStudent update: ").strip()
        if message.casefold() == "quit":
            break
        if not message:
            continue

        config = {"configurable": {"thread_id": str(uuid.uuid4())}}
        try:
            result = graph.invoke({"message": message}, config)
        except (OutputParserException, ValidationError) as error:
            print(f"HackTrack: Could not extract a valid record: {error}")
            continue

        if "__interrupt__" in result:
            approval = result["__interrupt__"][0].value
            print("Owner review:", approval["application"])
            decision = input("Approve this save? yes/no: ").strip()
            result = graph.invoke(Command(resume=decision), config)

        print("HackTrack:", result.get("reply", "Workflow finished without a reply."))


if __name__ == "__main__":
    main()
