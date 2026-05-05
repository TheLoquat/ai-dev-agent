from __future__ import annotations

from typing import Any

from ai_dev_agent import templates
from ai_dev_agent.agents.base import BaseAgent
from ai_dev_agent.models import AgentResult, GeneratedFile


class CoderAgent(BaseAgent):
    name = "Coder Agent"
    role = "You are a senior Python engineer who writes simple, testable application code."

    def run(self, context: dict[str, Any]) -> AgentResult:
        plan = context["architecture"]
        project_name = plan["project_name"]
        _ = self.complete(f"Generate code for project {project_name}")
        files = [
            GeneratedFile("README.md", templates.todo_readme(project_name), "Generated project README"),
            GeneratedFile("requirements.txt", templates.todo_requirements(), "Runtime and test dependencies"),
            GeneratedFile("pyproject.toml", templates.todo_pyproject(), "Generated project pytest configuration"),
            GeneratedFile("app/__init__.py", templates.todo_init(), "Python package marker"),
            GeneratedFile("app/schemas.py", templates.todo_schemas(), "Pydantic request and response models"),
            GeneratedFile("app/store.py", templates.todo_store(), "In-memory Todo repository"),
            GeneratedFile("app/main.py", templates.todo_main(), "FastAPI route definitions"),
        ]
        public_data = {
            "files": [file.path for file in files],
            "implementation_notes": [
                "In-memory storage keeps the demo self-contained",
                "Pydantic models validate incoming payloads",
                "Routes return typed response models",
            ],
        }
        return AgentResult(
            self.name,
            "Generated the application source files for the planned FastAPI project.",
            public_data | {"_files_ref": files},
        )
