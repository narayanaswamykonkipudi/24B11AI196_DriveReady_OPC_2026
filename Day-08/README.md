# Day-08 - Supervisor and Agent Team

This day routes HackTrack messages to focused roles.

## What this builds

The supervisor routes a message to an application extraction role, a status support role, or a friendly fallback. Complete application drafts pause for the Day 7 owner approval before the operations role can save them.

Incomplete drafts ask for the missing hackathon or team details. They do not ask for approval or save a record. The supervisor has a step limit to prevent routing loops.

## Run

From the repository root, configure the Day 7 environment variables and run:

```text
uv run python Day-08/task.py
```

## Try these messages

At the `Student message:` prompt, try:

```text
What does shortlisted mean?
```

This is a status question and should not write to Supabase.

```text
Track Hackathon 2026 for Team Alpha. The deadline is 2026-12-10 and our status is finalist.
```

Review the draft and type `yes` to save it or `no` to decline it.

```text
We registered for Hackathon 2026.
```

The extraction role should ask for the missing team and must not ask for approval or save the incomplete draft.

Type `quit` at the message prompt to exit.

## Common cases handled

- A status question goes to support rather than the save workflow.
- Missing hackathon or team details are requested before approval.
- A `no` decision does not save the draft.
- A supervisor step limit stops accidental routing loops.

## Output

The terminal prints the final HackTrack reply. Complete application updates show an owner-review draft and ask for approval; exact model responses depend on the message and configured Groq service.
