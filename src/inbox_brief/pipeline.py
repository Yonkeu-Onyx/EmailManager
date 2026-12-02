"""Connects an email source and an AI provider. Knows nothing about Gmail or Ollama."""
from dataclasses import dataclass

from inbox_brief.email_sources.base import EmailSource
from inbox_brief.models import Email, Summary
from inbox_brief.providers.base import LLMProvider


@dataclass(frozen=True)
class Result:
    email: Email
    summary: Summary


def summarize_latest(source: EmailSource, provider: LLMProvider, limit: int) -> list[Result]:
    return [Result(e, provider.summarize(e)) for e in source.fetch_latest(limit)]
