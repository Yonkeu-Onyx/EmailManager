"""Reads emails from a mailbox over IMAP. Read-only: nothing is modified."""
import email
import imaplib
import re
from email.header import decode_header, make_header
from email.message import Message
from email.utils import parseaddr

from inbox_brief.models import Email

MAX_BODY_CHARS = 1500


def clean_header(value: str | None) -> str:
    """Decode headers like '=?UTF-8?Q?...?=' into readable text."""
    if not value:
        return ""
    return str(make_header(decode_header(value)))


def get_body(msg: Message) -> str:
    """Return the readable text of an email (plain text preferred, HTML as fallback)."""
    plain, html = "", ""
    for part in msg.walk():
        if part.get_content_disposition() == "attachment":
            continue
        ctype = part.get_content_type()
        if ctype not in ("text/plain", "text/html"):
            continue
        payload = part.get_payload(decode=True)
        if payload is None:
            continue
        text = payload.decode(part.get_content_charset() or "utf-8", errors="replace")
        if ctype == "text/plain" and not plain:
            plain = text
        elif ctype == "text/html" and not html:
            html = text
    if plain:
        return plain
    html = re.sub(r"(?is)<(script|style).*?>.*?</\1>", " ", html)
    return re.sub(r"<[^>]+>", " ", html)


class ImapSource:
    def __init__(self, host: str, address: str, password: str) -> None:
        self._host = host
        self._address = address
        self._password = password

    def fetch_latest(self, limit: int) -> list[Email]:
        emails: list[Email] = []
        with imaplib.IMAP4_SSL(self._host) as imap:
            imap.login(self._address, self._password)
            imap.select("INBOX", readonly=True)  # read-only: nothing is modified
            _, data = imap.search(None, "ALL")
            latest_ids = data[0].split()[-limit:]
            for msg_id in reversed(latest_ids):
                _, msg_data = imap.fetch(msg_id, "(BODY.PEEK[])")
                msg = email.message_from_bytes(msg_data[0][1])
                body = re.sub(r"\s+", " ", get_body(msg)).strip()
                sender = parseaddr(clean_header(msg["From"]))[0] or parseaddr(msg["From"])[1]
                emails.append(
                    Email(
                        sender=sender,
                        subject=clean_header(msg["Subject"]) or "(no subject)",
                        body=body[:MAX_BODY_CHARS],
                    )
                )
        return emails
