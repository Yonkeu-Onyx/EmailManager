from inbox_brief.models import Category, Email, Summary
from inbox_brief.pipeline import summarize_latest


class FakeSource:
    def __init__(self, emails):
        self._emails = emails

    def fetch_latest(self, limit):
        return self._emails[:limit]


class FakeProvider:
    def summarize(self, email):
        return Summary(Category.UPDATES, f"Summary of: {email.subject}")


EMAILS = [
    Email("Shop", "Your order has shipped", "Tracking number 12345."),
    Email("Alex", "Lunch tomorrow?", "Are you free at noon?"),
    Email("Bank", "Statement ready", "Your statement is available."),
]


def test_pipeline_summarizes_every_email():
    results = summarize_latest(FakeSource(EMAILS), FakeProvider(), limit=10)
    assert len(results) == 3
    assert results[0].summary.text == "Summary of: Your order has shipped"


def test_pipeline_respects_limit():
    results = summarize_latest(FakeSource(EMAILS), FakeProvider(), limit=2)
    assert len(results) == 2


def test_pipeline_with_no_emails_returns_empty_list():
    assert summarize_latest(FakeSource([]), FakeProvider(), limit=5) == []
