"""Checks that the sample email file itself is well-formed."""
import json
from collections import Counter
from pathlib import Path

from inbox_brief.models import Category

SAMPLE_FILE = Path(__file__).parent.parent / "data" / "sample_emails.json"


def load():
    return json.loads(SAMPLE_FILE.read_text(encoding="utf-8"))


def test_every_email_has_required_fields():
    for item in load():
        assert {"sender", "subject", "body", "expected_category"} <= item.keys()


def test_expected_categories_are_valid():
    valid = {c.value for c in Category}
    assert all(item["expected_category"] in valid for item in load())


def test_every_category_has_at_least_five_examples():
    counts = Counter(item["expected_category"] for item in load())
    assert all(counts[c.value] >= 5 for c in Category)


def test_first_five_emails_are_a_mix_of_categories():
    first_five = {item["expected_category"] for item in load()[:5]}
    assert len(first_five) == 5
