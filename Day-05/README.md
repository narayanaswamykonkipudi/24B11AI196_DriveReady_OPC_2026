# Day-05 - Memory and RAG

This day adds HackTrack knowledge retrieval and isolated conversation memory.

## What I built

- A small HackTrack knowledge base
- Simple fact retrieval
- Separate memory for each `thread_id`
- A fallback answer when Groq is not configured

## Files

- `task.py` - retrieval and conversation memory

## Run

```text
python Day-05/task.py
```

Set `GROQ_API_KEY` to send retrieved facts to the chat model.

## Problems I found and how I fixed them

- No Groq key was required for local testing, so the script uses the knowledge base directly.
- The script keeps each thread in a separate dictionary entry.

## Output

```text
Knowledge base:
- shortlisted means the team passed the first selection stage.
- registered means the team has submitted the initial registration.

Thread student-1:
[{'role': 'user', 'content': 'What does shortlisted mean?'}, {'role': 'assistant', 'content': 'Knowledge base:\n- shortlisted means the team passed the first selection stage.\n- registered means the team has submitted the initial registration.'}]

Thread student-2:
Knowledge base:
- winner means the team won or received first-place recognition.
- registered means the team has submitted the initial registration.

Thread student-1 again:
Knowledge base:
- finalist means the team is selected for the final stage.
- registered means the team has submitted the initial registration.
```
