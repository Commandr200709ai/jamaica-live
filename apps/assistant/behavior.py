from __future__ import annotations

import random
from datetime import datetime
from typing import Sequence


class Assistant:
    def __init__(self, name: str = "Commander") -> None:
        self.name = name
        self.jokes: Sequence[str] = (
            "Why did the developer go broke? Because they used up all their cache.",
            "Why do programmers prefer dark mode? Because light attracts bugs.",
            "How do you comfort a JavaScript bug? You console it.",
        )
        self.fallback = (
            "I’m still learning, Commander. Try asking me for a joke, the time, or a workspace status.",
        )

    def get_response(self, message: str) -> str:
        text = message.strip().lower()
        if not text:
            return "Say something and I’ll do my best to answer."

        if any(greet in text for greet in ("hello", "hi", "hey", "greetings")):
            return f"Hello, {self.name}. I’m your assistant. Ask me about the workspace or for a joke."

        if "help" in text:
            return self._help_text()

        if "time" in text:
            return f"It’s {datetime.now().strftime('%H:%M:%S')} right now."

        if "joke" in text:
            return self._get_joke()

        if "workspace" in text or "project" in text:
            return "The workspace has a starter Python assistant, docs, tests, and a simple web API."

        if "run" in text or "start" in text:
            return "Use the CLI or the web interface to interact with me. Run the app and choose the chat option."

        if "thank" in text:
            return "You’re welcome, Commander. I’m here to help."

        return self._fallback_response()

    def _get_joke(self) -> str:
        return random.choice(self.jokes)

    def _help_text(self) -> str:
        return (
            "Ask me for a joke, the current time, or the workspace status. "
            "You can also say hello or thank you."
        )

    def _fallback_response(self) -> str:
        return random.choice(self.fallback)
