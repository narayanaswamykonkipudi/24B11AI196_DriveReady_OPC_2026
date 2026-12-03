import email
import imaplib
import os
from dataclasses import dataclass
from email.header import decode_header, make_header
from email.message import Message
from typing import Iterable

from dotenv import load_dotenv


@dataclass(frozen=True)
class InboxMessage:
    """A read-only view of the sender, subject and text body of an email."""

    sender: str
    subject: str
    body: str


def _decode_header_value(value: str | None) -> str:
    """Decode an RFC 2047 email header into readable text."""
    if not value:
        return ""
    return str(make_header(decode_header(value)))


def _decode_part(part: Message) -> str:
    """Decode one text email part, replacing invalid character sequences."""
    payload = part.get_payload(decode=True)
    if payload is None:
        return ""
    charset = part.get_content_charset() or "utf-8"
    try:
        return payload.decode(charset, errors="replace")
    except LookupError:
        return payload.decode("utf-8", errors="replace")


def _plain_text_parts(message: Message) -> Iterable[str]:
    """Yield non-attachment plain-text bodies from an email message."""
    parts = message.walk() if message.is_multipart() else (message,)
    for part in parts:
        if part.get_content_type() != "text/plain":
            continue
        if part.get_content_disposition() == "attachment":
            continue
        body = _decode_part(part).strip()
        if body:
            yield body


def _parse_email(raw_message: bytes) -> InboxMessage:
    """Parse an email payload into its basic text fields."""
    parsed = email.message_from_bytes(raw_message)
    return InboxMessage(
        sender=_decode_header_value(parsed.get("From")),
        subject=_decode_header_value(parsed.get("Subject")),
        body="\n".join(_plain_text_parts(parsed)),
    )


def fetch_unread_messages() -> list[InboxMessage]:
    """Fetch a bounded batch of unread Gmail messages without marking them read."""
    load_dotenv()
    username = os.getenv("MAIL_USERNAME")
    app_password = os.getenv("MAIL_APP_PASSWORD")
    folder = os.getenv("MAIL_FOLDER", "INBOX")
    try:
        limit = int(os.getenv("MAIL_MAX_MESSAGES", "30"))
    except ValueError as error:
        raise ValueError("MAIL_MAX_MESSAGES must be a positive integer.") from error

    if not username or not app_password:
        raise RuntimeError("Set MAIL_USERNAME and MAIL_APP_PASSWORD in the root .env.")
    if limit < 1:
        raise ValueError("MAIL_MAX_MESSAGES must be a positive integer.")

    client = imaplib.IMAP4_SSL("imap.gmail.com")
    try:
        client.login(username, app_password)
        status, _ = client.select(folder, readonly=True)
        if status != "OK":
            raise RuntimeError(f"Could not open the IMAP folder {folder!r}.")

        status, search_result = client.uid("search", None, "UNSEEN")
        if status != "OK":
            raise RuntimeError("Could not search for unread email messages.")

        identifiers = search_result[0].split() if search_result and search_result[0] else []
        messages: list[InboxMessage] = []
        for identifier in identifiers[-limit:]:
            status, response = client.uid("fetch", identifier, "(BODY.PEEK[])")
            if status != "OK":
                raise RuntimeError(f"Could not fetch unread email UID {identifier!r}.")
            raw_message = next(
                (item[1] for item in response if isinstance(item, tuple)),
                None,
            )
            if raw_message is None:
                raise RuntimeError(f"The email UID {identifier!r} had no message body.")
            messages.append(_parse_email(raw_message))
        return messages
    finally:
        try:
            client.close()
        finally:
            client.logout()


def is_application_related(message: InboxMessage) -> bool:
    """Keep likely hackathon updates and exclude common bulk-mail terms."""
    text = f"{message.subject}\n{message.body}".casefold()
    application_terms = (
        "hackathon",
        "hackathons",
        "team",
        "idea_submitted",
        "shortlisted",
        "finalist",
        "winner",
        "submission",
        "registration",
        "rejected",
    )
    bulk_mail_terms = (
        "newsletter",
        "weekly digest",
        "unsubscribe",
        "promotion",
        "coupon",
    )
    return any(term in text for term in application_terms) and not any(
        term in text for term in bulk_mail_terms
    )
