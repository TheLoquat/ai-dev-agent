from __future__ import annotations

from typing import Any

from ai_dev_agent.agents.base import BaseAgent
from ai_dev_agent.models import AgentResult


class ProductAgent(BaseAgent):
    name = "Product Agent"
    role = "You are a pragmatic product manager who converts vague requests into scoped software briefs."

    def run(self, context: dict[str, Any]) -> AgentResult:
        request = str(context["request"])
        lower = request.lower()
        is_todo = any(token in lower for token in ["todo", "task"])
        is_api = any(token in lower for token in ["api", "fastapi", "backend"])
        product_type = "FastAPI Todo API" if is_todo or is_api else "Python application prototype"
        ai_note = self.complete(f"Create product brief for: {request}")
        brief = {
            "raw_request": request,
            "product_type": product_type,
            "target_users": [
                "solo developers",
                "small teams building internal tools",
                "reviewers who need a reproducible demo",
            ],
            "problem": (
                "People can describe small software needs quickly, but turning the idea into a "
                "tested, documented, runnable prototype still requires repetitive engineering work."
            ),
            "scope": [
                "Generate a small maintainable application",
                "Generate tests for key behavior",
                "Generate project documentation",
                "Keep an agent-by-agent audit log",
            ],
            "out_of_scope": [
                "production authentication",
                "persistent cloud database",
                "payment or user management features",
            ],
            "acceptance_criteria": [
                "The generated project has a clear README",
                "The generated project includes tests",
                "The code can run locally without private services",
                "Agent logs explain how the artifact was produced",
            ],
            "provider_observation": ai_note,
        }
        return AgentResult(self.name, "Converted the raw request into a scoped, reviewable product brief.", brief)
