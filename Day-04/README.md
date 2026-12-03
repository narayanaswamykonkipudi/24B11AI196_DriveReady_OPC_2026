# Day-04 - Tools and Databases

This day extracts structured HackTrack data and saves records to Supabase.

## What I built

- A Pydantic `HackathonApplication` model
- Status validation
- A LangChain save tool
- An upsert using `hackathon + team`
- A local fallback when Supabase is not configured

## Files

- `task.py` - Pydantic model and database tool

## Run

```text
python Day-04/task.py
```

Set `SUPABASE_URL` and `SUPABASE_KEY` to save data in Supabase.

## Problems I found and how I fixed them

- The LangChain tool needed the Pydantic application nested under the `application` argument, so the example now invokes it with that structure.
- Supabase was not configured, so the script saved the record locally.

## Output

```text
Saved locally: Team Alpha in Hackathon 2026.
Saved locally: Team Alpha in Hackathon 2026.
```
