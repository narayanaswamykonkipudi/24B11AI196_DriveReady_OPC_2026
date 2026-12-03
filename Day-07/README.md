# Day-07 - Owner Approval

This day pauses before saving a HackTrack record and resumes after the owner responds.

## What I built

- Structured extraction for hackathon, team, deadline and status
- A LangGraph approval interrupt
- A checkpointed `thread_id` for resuming the same request
- A save step that runs only after an exact `yes`
- A local fallback when Supabase is not configured
- Shared integrations and workflow helpers in `hacktrack/`

## Files

- `task.py` - extraction, approval, resume and save workflow

## Run

```text
uv run python Day-07/task.py
```

Set `GROQ_API_KEY` in `.env` to run extraction. Set `SUPABASE_URL` and `SUPABASE_KEY` to save approved records in Supabase. Missing hackathon or team details are requested before owner approval.

## Common cases handled

- Missing `GROQ_API_KEY` stops the workflow with a clear setup error.
- Missing hackathon or team details are returned for correction instead of pausing for approval or saving.
- A `no` approval decision ends the workflow without saving.

## Output

The terminal shows the extracted draft, asks `Approve this save? yes/no:`, and prints the save confirmation or rejection response. The extracted fields and save result depend on the message and configured services.
