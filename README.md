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

[Day-07](Day-07) | Owner approval | Human approval interrupt and checkpoint resume

[Day-08](Day-08) | Supervisor team | Role hand-offs, bounded routing and owner approval

[Day-09](Day-09) | Inbox and storage | Read-only Gmail intake, approval and Supabase

Each day folder includes its `task.py` exercise and a README with setup and usage details.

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
- Gmail IMAP (`imaplib`)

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
python Day-07/task.py
python Day-08/task.py
python Day-09/task.py
```

## Supabase setup

The Day 4–9 saved-record workflows can use a Supabase table.

Day 7 pauses for owner approval before saving. It requires `GROQ_API_KEY`; Supabase is optional and uses the local fallback when not configured.

Day 8 routes messages through a supervisor and focused roles, and uses the Day 7 approval workflow before saving.

Day 9 additionally requires Gmail IMAP settings in `.env`. It reads unread emails in read-only mode and does not change mailbox state.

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
- Day 9 uses Gmail IMAP in read-only mode; the unread messages remain unread after processing.

## Author

- Narayanaswamy K

## Output

Model replies, token usage, database confirmations and inbox counts depend on your credentials and input data. Run the individual day scripts to see their output.
