"""The command you run: python -m inbox_brief"""
import time

from inbox_brief.config import Settings, load_settings
from inbox_brief.email_sources import EmailSource, ImapSource, SampleSource
from inbox_brief.pipeline import summarize_latest
from inbox_brief.providers import OllamaProvider


def build_source(settings: Settings) -> EmailSource:
    """Choose where emails come from, based on the settings."""
    if settings.email_source == "imap":
        return ImapSource(settings.imap_host, settings.email_address, settings.email_app_password)
    return SampleSource(settings.sample_path)


def main() -> None:
    settings = load_settings()
    source = build_source(settings)
    provider = OllamaProvider(settings.ollama_model)

    origin = "your inbox (read-only)" if settings.email_source == "imap" else "sample emails"
    print(f"Reading {settings.how_many} emails from {origin}...\n")
    start = time.perf_counter()
    results = summarize_latest(source, provider, settings.how_many)
    elapsed = time.perf_counter() - start

    for r in results:
        print(f"From:     {r.email.sender}")
        print(f"Subject:  {r.email.subject}")
        print(f"Category: {r.summary.category.value}")
        print(f"Summary:  {r.summary.text}\n")
    print(f"Done: {len(results)} emails in {elapsed:.1f}s with {settings.ollama_model}.")


if __name__ == "__main__":
    main()
