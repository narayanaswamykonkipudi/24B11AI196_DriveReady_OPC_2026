import os
from typing import Optional

from pydantic import BaseModel, Field

try:
    from dotenv import load_dotenv
except ImportError:
    def load_dotenv() -> bool:
        """Provide a no-op when python-dotenv is not installed."""
        return False

try:
    from langchain_core.tools import tool
    LANGCHAIN_AVAILABLE = True
except ImportError:
    LANGCHAIN_AVAILABLE = False

    def tool(function):
        """Leave the save function usable when LangChain is not installed."""
        return function

try:
    from supabase import create_client
except ImportError:
    create_client = None


SUPPORTED_STATUSES = {
    "registered",
    "idea_submitted",
    "shortlisted",
    "finalist",
    "rejected",
    "winner",
}


class HackathonApplication(BaseModel):
    """Validate the fields used for one HackTrack entry."""

    hackathon: str = Field(min_length=1)
    team: str = Field(min_length=1)
    deadline: Optional[str] = None
    status: str = "registered"

    def validate_status(self) -> "HackathonApplication":
        """Reject statuses outside the supported HackTrack choices."""
        if self.status not in SUPPORTED_STATUSES:
            raise ValueError(
                f"Status must be one of: {', '.join(sorted(SUPPORTED_STATUSES))}"
            )
        return self


records: dict[tuple[str, str], dict] = {}


@tool
def save_hackathon(application: HackathonApplication) -> str:
    """Save or update a hackathon record using hackathon and team as a unique key."""
    application = application.validate_status()
    key = (application.hackathon.strip().lower(), application.team.strip().lower())
    record = application.model_dump()

    load_dotenv()
    supabase_url = os.getenv("SUPABASE_URL")
    supabase_key = os.getenv("SUPABASE_KEY")

    if create_client is not None and supabase_url and supabase_key:
        supabase = create_client(supabase_url, supabase_key)
        supabase.table("hackathons").upsert(
            record,
            on_conflict="hackathon,team",
        ).execute()
        return f"Saved {application.team} in {application.hackathon}."

    records[key] = record
    return f"Saved locally: {application.team} in {application.hackathon}."


def main() -> None:
    """Demonstrate saving the same hackathon record twice."""
    try:
        application = HackathonApplication(
            hackathon="Hackathon 2026",
            team="Team Alpha",
            deadline="2026-12-31",
            status="shortlisted",
        )
        application_data = application.model_dump()
        if LANGCHAIN_AVAILABLE:
            print(save_hackathon.invoke({"application": application_data}))
            print(save_hackathon.invoke({"application": application_data}))
        else:
            print(save_hackathon(application))
            print(save_hackathon(application))
    except ValueError as error:
        print(f"Invalid record: {error}")


if __name__ == "__main__":
    main()
