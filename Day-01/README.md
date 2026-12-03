# Day-01 - LLM Basics

This day introduces the basic structure of an LLM request.

## What I built

- A HackTrack system prompt
- Human questions sent to a Groq chat model
- The model response and token usage output

## Files

- `task.py` - Day 1 implementation

## Run

```text
python Day-01/task.py
```

Set `GROQ_API_KEY` in the root `.env` file before running.

## Problems I found and how I fixed them

- The original `task.py` ended with incomplete Python syntax, so I replaced it with a runnable basic LLM example.

## Output

The script prints each question, the model's response, and the token usage returned by Groq. The response and token counts depend on the live model call.
