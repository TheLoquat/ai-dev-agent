from __future__ import annotations

from abc import ABC, abstractmethod


class LLMProvider(ABC):
    """Small provider interface used by agents."""

    name: str = "base"

    @abstractmethod
    def complete(self, system_prompt: str, user_prompt: str) -> str:
        """Return a completion for a prompt pair."""
