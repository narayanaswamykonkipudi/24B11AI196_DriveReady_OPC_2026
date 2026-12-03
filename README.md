# 24B11AI196 - DriveReady OPC 2026

This repository contains the Python exercises and projects completed for the DriveReady OPC 2026 program.

It follows the development of **HackTrack**, a friendly assistant that helps students track hackathon applications.

The exercises progress from direct LLM calls to conversation memory, structured output, tools, retrieval-augmented generation (RAG), databases and LangGraph workflows.

## What HackTrack does

- Tracks a hackathon and team
- Stores the hackathon deadline
- Saves and updates the hackathon status
- Explains hackathon statuses
- Calculates the days remaining until a deadline
- Prevents duplicate hackathon-and-team records
- Keeps separate conversation histories
- Answers questions from a small HackTrack knowledge base

Supported statuses are:

- `registered`
- `idea_submitted`
- `shortlisted`
- `finalist`
- `rejected`
- `winner`

## Repository structure

Directory | Topic | Main concepts

[Day-01](Day-01) | LLM basics | System prompts, API calls and token usage

[Day-02](Day-02) | Prompts and memory | Conversation history, dictionaries and type hints

[Day-03](Day-03) | LangChain and agents | Chains, test files, prompt evaluation

[Day-04](Day-04) | Tools and databases | Pydantic, LangChain tools, Supabase

[Day-05](Day-05) | Memory and RAG | ChromaDB, embeddings, `thread_id`

[Day-06](Day-06) | Workflows | LangGraph nodes, routing and state

## Technology stack

- Python 3.14
- `uv`
- LangChain
- Groq
- Pydantic
- Supabase
- ChromaDB
- LangGraph
- `python-dotenv`

## Getting started

### 1. Install uv

Follow the official uv installation guide.

### 2. Enter the repository

```text
cd 24B11AI196_DriveReady_OPC_2026
```

### 3. Install dependencies

```text
uv sync
```

### 4. Configure environment variables

Copy `.env.example` to `.env` in the repository root and add your own credentials:

```text
Copy-Item .env.example .env
```

Keep `.env` private. Do not commit API keys or database credentials.

## Running the exercises

Run each exercise from the repository root:

```text
python Day-01/task.py
python Day-02/task.py
python Day-03/task.py
python Day-04/task.py
python Day-05/task.py
python Day-06/task.py
```

## Supabase setup

The Day 4–6 saved-record workflows can use a Supabase table.

A HackTrack record uses fields similar to:

```text
hackathon
team
deadline
status
```

The table should enforce uniqueness on `hackathon + team`.

## Development notes

- Use separate terminal sessions or `thread_id` values to test isolated conversations.
- Run a prompt test after changing system instructions.
- The scripts have fallback behavior when optional packages or environment variables are missing.

## Author

- Narayanaswamy K

## Output

```text
<!-- fill after running uv sync and the complete exercise suite -->
```
