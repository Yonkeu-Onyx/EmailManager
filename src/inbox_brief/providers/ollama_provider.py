"""AI provider that runs a model locally through Ollama. Nothing leaves your computer."""
import ollama

from inbox_brief.models import Email, Summary
from inbox_brief.providers.base import SYSTEM_PROMPT, build_user_message, parse_response


class OllamaProvider:
    def __init__(self, model: str) -> None:
        self.model = model

    def summarize(self, email: Email) -> Summary:
        response = ollama.chat(
            model=self.model,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": build_user_message(email)},
            ],
            format="json",
            options={"temperature": 0},
        )
        return parse_response(response["message"]["content"])
