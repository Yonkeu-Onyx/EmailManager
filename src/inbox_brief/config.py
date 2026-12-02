"""Reads settings from the environment (.env file)."""
import os
from dataclasses import dataclass

from dotenv import load_dotenv

VALID_SOURCES = ("sample", "imap")


@dataclass(frozen=True)
class Settings:
    email_source: str = "sample"
    email_address: str = ""
    email_app_password: str = ""
    imap_host: str = "imap.gmail.com"
    sample_path: str = "data/sample_emails.json"
    ollama_model: str = "llama3.2:3b"
    how_many: int = 5


def load_settings() -> Settings:
    load_dotenv()
    source = os.getenv("EMAIL_SOURCE", "sample").lower()
    if source not in VALID_SOURCES:
        raise SystemExit(f"EMAIL_SOURCE must be one of {VALID_SOURCES}, not '{source}'.")

    address = os.getenv("EMAIL_ADDRESS", "")
    password = os.getenv("EMAIL_APP_PASSWORD", "")
    if source == "imap" and not (address and password):
        raise SystemExit(
            "EMAIL_SOURCE=imap needs EMAIL_ADDRESS and EMAIL_APP_PASSWORD. Check your .env file."
        )

    return Settings(
        email_source=source,
        email_address=address,
        email_app_password=password,
        imap_host=os.getenv("IMAP_HOST", "imap.gmail.com"),
        sample_path=os.getenv("SAMPLE_EMAILS_PATH", "data/sample_emails.json"),
        ollama_model=os.getenv("OLLAMA_MODEL", "llama3.2:3b"),
        how_many=int(os.getenv("HOW_MANY", "5")),
    )
