# Day-03 - LangChain and Agents

This day builds LangChain prompt chains and runs prompt tests.

## What I built

- A HackTrack system prompt
- A LangChain chat prompt
- A Groq chat model chain
- A basic prompt test runner
- Support for loading questions from `prompts.csv`

## Files

- `task.py` - prompt chain and test runner

## Run

```text
python Day-03/task.py
```

Set `GROQ_API_KEY` in `.env` before running the model chain.

## Problems I found and how I fixed them

- LangChain is installed but no Groq API key was set, so the script now stops before creating the chat model.
- `prompts.csv` was not present, so the script prints a clear missing-file message.

## Output

```text
Question: What does the finalist status mean?
Result: LangChain or GROQ_API_KEY is not configured.
Question: Track Team Alpha for Hackathon 2026.
Result: LangChain or GROQ_API_KEY is not configured.
Question: Which hackathon statuses are supported?
Result: LangChain or GROQ_API_KEY is not configured.
Prompt test file not found: prompts.csv
```
