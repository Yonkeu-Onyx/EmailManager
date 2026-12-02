"""Reads made-up emails from a JSON file. Safe for demos and tests: no account needed."""
import json
from pathlib import Path

from inbox_brief.models import Email


class SampleSource:
    def __init__(self, path: str | Path) -> None:
        self._path = Path(path)

    def fetch_latest(self, limit: int) -> list[Email]:
        if not self._path.exists():
            raise FileNotFoundError(f"Sample email file not found: {self._path}")
        with self._path.open(encoding="utf-8") as file:
            items = json.load(file)
        return [
            Email(sender=item["sender"], subject=item["subject"], body=item["body"])
            for item in items[:limit]
        ]
