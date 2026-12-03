from datetime import date
from typing import Dict, List, TypedDict


HACKATHON_STATUSES = (
    "registered",
    "idea_submitted",
    "shortlisted",
    "finalist",
    "rejected",
    "winner",
)


class HackathonRecord(TypedDict):
    """Fields stored for one hackathon and team."""

    hackathon: str
    team: str
    deadline: str
    status: str


class HackTrackMemory:
    """Keep hackathon records and conversation messages in memory."""

    def __init__(self) -> None:
        """Create empty stores for records and conversation threads."""
        self.conversations: Dict[str, List[dict[str, str]]] = {}
        self.records: Dict[tuple[str, str], HackathonRecord] = {}

    def add_message(self, thread_id: str, role: str, content: str) -> None:
        """Append a message to the selected conversation thread."""
        self.conversations.setdefault(thread_id, []).append(
            {"role": role, "content": content}
        )

    def save_record(self, record: HackathonRecord) -> bool:
        """Insert or update a record and report whether it was new."""
        key = (record["hackathon"].strip().lower(), record["team"].strip().lower())
        if key in self.records:
            self.records[key] = record
            return False

        self.records[key] = record
        return True

    def find_record(self, hackathon: str, team: str) -> HackathonRecord | None:
        """Find a saved record by its case-insensitive unique key."""
        key = (hackathon.strip().lower(), team.strip().lower())
        return self.records.get(key)

    def days_until_deadline(self, deadline: str) -> int:
        """Return the number of days between today and an ISO deadline."""
        deadline_date = date.fromisoformat(deadline)
        return (deadline_date - date.today()).days


def main() -> None:
    """Run a small in-memory conversation and deadline example."""
    hack_track = HackTrackMemory()
    thread_id = "demo"

    hack_track.add_message(thread_id, "user", "Track our hackathon.")
    hack_track.add_message(thread_id, "assistant", "Which hackathon and team?")

    record: HackathonRecord = {
        "hackathon": "Hackathon 2026",
        "team": "Team Alpha",
        "deadline": "2026-12-31",
        "status": "registered",
    }

    saved = hack_track.save_record(record)
    print("New record:" if saved else "Record updated:")
    print(record)
    print("Conversation:")
    print(hack_track.conversations[thread_id])
    print("Days left:", hack_track.days_until_deadline(record["deadline"]))


if __name__ == "__main__":
    main()
