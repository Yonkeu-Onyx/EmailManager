"""The contract every email source must follow."""
from typing import Protocol

from inbox_brief.models import Email


class EmailSource(Protocol):
    def fetch_latest(self, limit: int) -> list[Email]:
        """Return the most recent emails, newest first."""
        ...
