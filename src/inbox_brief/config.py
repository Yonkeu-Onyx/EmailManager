"""Reads settings from the environment (.env file)."""
import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    email_address: str
    email_app_password: str
    imap_host: str = "imap.gmail.com"
    ollama_model: str = "llama3.2:3b"
    how_many: int = 5


def load_settings() -> Settings:
    load_dotenv()
    try:
        address = os.environ["EMAIL_ADDRESS"]
        password = os.environ["EMAIL_APP_PASSWORD"]
    except KeyError as missing:
        raise SystemExit(f"Missing setting {missing}. Check your .env file.") from None
    return Settings(
        email_address=address,
        email_app_password=password,
        imap_host=os.getenv("IMAP_HOST", "imap.gmail.com"),
        ollama_model=os.getenv("OLLAMA_MODEL", "llama3.2:3b"),
        how_many=int(os.getenv("HOW_MANY", "5")),
    )
