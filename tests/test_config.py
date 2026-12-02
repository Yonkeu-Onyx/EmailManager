import pytest

from inbox_brief.config import load_settings

ENV_NAMES = ["EMAIL_SOURCE", "EMAIL_ADDRESS", "EMAIL_APP_PASSWORD", "HOW_MANY"]


@pytest.fixture(autouse=True)
def clean_environment(monkeypatch):
    """Start every test with no settings, and don't read a real .env file."""
    monkeypatch.setattr("inbox_brief.config.load_dotenv", lambda: None)
    for name in ENV_NAMES:
        monkeypatch.delenv(name, raising=False)


def test_default_source_is_sample_and_needs_no_credentials():
    settings = load_settings()
    assert settings.email_source == "sample"


def test_imap_without_credentials_exits_with_clear_message(monkeypatch):
    monkeypatch.setenv("EMAIL_SOURCE", "imap")
    with pytest.raises(SystemExit, match="EMAIL_ADDRESS"):
        load_settings()


def test_imap_with_credentials_is_accepted(monkeypatch):
    monkeypatch.setenv("EMAIL_SOURCE", "imap")
    monkeypatch.setenv("EMAIL_ADDRESS", "me@example.com")
    monkeypatch.setenv("EMAIL_APP_PASSWORD", "secret")
    settings = load_settings()
    assert settings.email_source == "imap"
    assert settings.email_address == "me@example.com"


def test_unknown_source_is_rejected(monkeypatch):
    monkeypatch.setenv("EMAIL_SOURCE", "carrier-pigeon")
    with pytest.raises(SystemExit, match="EMAIL_SOURCE"):
        load_settings()


def test_how_many_is_converted_to_a_number(monkeypatch):
    monkeypatch.setenv("HOW_MANY", "12")
    assert load_settings().how_many == 12
