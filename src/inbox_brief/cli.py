"""The command you run: python -m inbox_brief"""
import time

from inbox_brief.config import load_settings
from inbox_brief.email_sources import ImapSource
from inbox_brief.pipeline import summarize_latest
from inbox_brief.providers import OllamaProvider


def main() -> None:
    settings = load_settings()
    source = ImapSource(settings.imap_host, settings.email_address, settings.email_app_password)
    provider = OllamaProvider(settings.ollama_model)

    print(f"Reading your latest {settings.how_many} emails (read-only)...\n")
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
