# Day-09 - Inbox and Storage

This day reads unread Gmail messages in read-only mode and sends likely hackathon updates through the HackTrack supervisor and owner-approval workflow.

## What this builds

- Read-only Gmail IMAP access
- A limited batch of unread emails
- A local subject and body filter for hackathon-related updates
- Hackathon extraction with owner approval before saving
- Supabase storage, with a local fallback when Supabase is not configured

Email text is treated as untrusted data. The importer does not mark messages read, delete them, move them, or process attachments.

## Configure Gmail

Add these settings to the ignored `.env` file:

```text
MAIL_USERNAME=you@gmail.com
MAIL_APP_PASSWORD=your_gmail_app_password
MAIL_FOLDER=INBOX
MAIL_MAX_MESSAGES=30
```

Enable IMAP for the Gmail account and use a Google App Password, not your normal account password. Keep the password private and do not commit `.env`.

## Run

From the repository root:

```text
uv run python Day-09/task.py
```

`GROQ_API_KEY` is required for extraction. `SUPABASE_URL` and `SUPABASE_KEY` are optional; without them approved records use the local fallback.

## Sample test email

Send a test email to the configured mailbox and leave it unread:

```text
Subject: Hackathon status update

Team Alpha registered for Hackathon 2026.
Our status is finalist and the deadline is 2026-12-10.
```

The importer should show a review draft before saving. Type `yes` to save it or `no` to decline it. The message remains unread after processing; mark it read in Gmail if you do not want it offered again on the next run.

## Problems I found and how I fixed them

- The importer selects the mailbox as read-only and fetches with `BODY.PEEK[]`, so processing does not mark messages as read.
- Missing Gmail settings and an invalid message limit produce clear errors before the inbox is processed.

## Output

The script reports the unread-email count and how many messages pass the local filter, then shows an owner-review draft for each candidate. Counts and extracted fields depend on the configured inbox and message contents.
