from __future__ import annotations

from .base import LLMProvider


class MockLLMProvider(LLMProvider):
    """Deterministic provider that makes the repository runnable offline."""

    name = "mock"

    def complete(self, system_prompt: str, user_prompt: str) -> str:
        topic = user_prompt.strip().splitlines()[0][:90] if user_prompt.strip() else "software request"
        return (
            "Mock analysis: the request is suitable for a small, testable Python project. "
            f"Primary topic: {topic}. The implementation should favor simple files, typed functions, "
            "clear tests, and a README that reviewers can reproduce locally."
        )
