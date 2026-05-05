from __future__ import annotations

from typing import Any

from ai_dev_agent import templates
from ai_dev_agent.agents.base import BaseAgent
from ai_dev_agent.models import AgentResult, GeneratedFile


class TestAgent(BaseAgent):
    name = "Test Agent"
    role = "You are a QA engineer who writes focused tests for generated code."

    def run(self, context: dict[str, Any]) -> AgentResult:
        _ = self.complete("Create tests for the generated Todo API")
        test_file = GeneratedFile(
            "tests/test_todo_api.py",
            templates.todo_tests(),
            "Pytest coverage for API lifecycle and validation",
        )
        checklist = [
            "Run pytest from the generated project root",
            "Start uvicorn app.main:app --reload",
            "Open /docs and create a todo manually",
            "Verify delete returns 204 and missing item returns 404",
        ]
        return AgentResult(
            self.name,
            "Generated automated tests and a manual verification checklist.",
            {
                "test_files": [test_file.path],
                "manual_checklist": checklist,
                "_files_ref": [test_file],
            },
        )
