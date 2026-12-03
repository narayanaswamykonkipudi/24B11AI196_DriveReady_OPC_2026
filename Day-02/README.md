# Day-02 - Prompts and Memory

This day adds a small in-memory conversation and HackTrack application data.

## What I built

- A conversation history with a `thread_id`
- Hackathon records stored in a dictionary
- A `HackathonRecord` typed dictionary
- A duplicate check using `hackathon + team`
- A deadline day counter
- The six HackTrack statuses

## Files

- `task.py` - memory and record implementation

## Run

```text
python Day-02/task.py
```

## Problems I found and how I fixed them

- A team name and hackathon name may use different letter case, so keys are converted to lowercase before lookup.
- The deadline is stored as an ISO string, so it is converted with `date.fromisoformat`.

## Output

```text
New record:
{'hackathon': 'Hackathon 2026', 'team': 'Team Alpha', 'deadline': '2026-12-31', 'status': 'registered'}
Conversation:
[{'role': 'user', 'content': 'Track our hackathon.'}, {'role': 'assistant', 'content': 'Which hackathon and team?'}]
Days left: 28
```
