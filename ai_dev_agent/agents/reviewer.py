from __future__ import annotations

from typing import Any

from ai_dev_agent.agents.base import BaseAgent
from ai_dev_agent.models import AgentResult, GeneratedFile


class ReviewAgent(BaseAgent):
    name = "Review Agent"
    role = "You are a careful code reviewer focused on correctness, maintainability, and demo risk."

    def run(self, context: dict[str, Any]) -> AgentResult:
        files: list[GeneratedFile] = context["files"]
        _ = self.complete("Review generated files for obvious risks")
        names = {file.path for file in files}
        required = {"README.md", "requirements.txt", "app/main.py", "app/store.py", "tests/test_todo_api.py"}
        missing = sorted(required - names)
        notes: list[str] = []
        if missing:
            notes.append(f"Missing required files: {', '.join(missing)}")
        if not any("HTTPException" in file.content for file in files):
            notes.append("API should include explicit 404 handling")
        if not any("TestClient" in file.content for file in files):
            notes.append("Tests should use FastAPI TestClient")
        if not notes:
            notes.append("No blocking review issues found for the demo scope")
        score = 100 if notes == ["No blocking review issues found for the demo scope"] else 80
        return AgentResult(
            self.name,
            "Reviewed the generated artifact for completeness and demo-readiness.",
            {
                "review_score": score,
                "blocking_issues": missing,
                "notes": notes,
                "production_followups": [
                    "Add persistent storage",
                    "Add authentication if used by multiple users",
                    "Add structured logging and observability",
                ],
            },
        )
