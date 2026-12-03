# Day-06 - Workflows

This day routes HackTrack requests through a LangGraph workflow.

## What I built

- A LangGraph state with a message and route
- A routing node
- A save node
- A status node
- A knowledge node
- A fallback router when LangGraph is unavailable

## Files

- `task.py` - LangGraph workflow and fallback router

## Run

```text
python Day-06/task.py
```

## Problems I found and how I fixed them

- Optional LangGraph imports may fail in a small environment, so the script now has a direct Python routing fallback.
- Routes are based on simple words such as `track`, `save`, `status`, `deadline` and `explain`.

## Output

```text
Input: Track Team Alpha for Hackathon 2026.
Route: save
Answer: The save node can store a HackTrack record using hackathon + team.
Input: What is my hackathon status?
Route: status
Answer: Supported statuses: registered, idea_submitted, shortlisted, finalist, rejected, winner
Input: Explain the finalist status.
Route: status
Answer: Supported statuses: registered, idea_submitted, shortlisted, finalist, rejected, winner
```
