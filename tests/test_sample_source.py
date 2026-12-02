from pathlib import Path

import pytest

from inbox_brief.email_sources import SampleSource

SAMPLE_FILE = Path(__file__).parent.parent / "data" / "sample_emails.json"


def test_returns_requested_number_of_emails():
    emails = SampleSource(SAMPLE_FILE).fetch_latest(limit=5)
    assert len(emails) == 5


def test_limit_larger_than_file_returns_everything():
    emails = SampleSource(SAMPLE_FILE).fetch_latest(limit=1000)
    assert len(emails) == 40


def test_accented_characters_are_read_correctly():
    emails = SampleSource(SAMPLE_FILE).fetch_latest(limit=40)
    assert any("é" in e.subject or "é" in e.body for e in emails)


def test_missing_file_gives_clear_error(tmp_path):
    with pytest.raises(FileNotFoundError, match="Sample email file not found"):
        SampleSource(tmp_path / "nope.json").fetch_latest(limit=1)
