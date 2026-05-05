from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any

from ai_dev_agent.models import AgentResult
from ai_dev_agent.providers import LLMProvider


class BaseAgent(ABC):
    name = "Base Agent"
    role = "Base role"

    def __init__(self, provider: LLMProvider) -> None:
        self.provider = provider

    @abstractmethod
    def run(self, context: dict[str, Any]) -> AgentResult:
        """Execute the agent and return structured output."""

    def complete(self, prompt: str) -> str:
        return self.provider.complete(self.role, prompt)
