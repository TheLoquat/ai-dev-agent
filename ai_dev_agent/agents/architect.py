from __future__ import annotations

from typing import Any

from ai_dev_agent.agents.base import BaseAgent
from ai_dev_agent.models import AgentResult


class ArchitectAgent(BaseAgent):
    name = "Architect Agent"
    role = "You are a software architect who favors small, testable, easy-to-review systems."

    def run(self, context: dict[str, Any]) -> AgentResult:
        product = context["product"]
        project_name = context["project_name"]
        _ = self.complete(f"Design architecture for {product['product_type']}")
        plan = {
            "project_name": project_name,
            "runtime": "Python 3.10+",
            "framework": "FastAPI",
            "storage": "in-memory repository for demo reproducibility",
            "testing": "pytest with FastAPI TestClient",
            "file_structure": [
                "README.md",
                "requirements.txt",
                "pyproject.toml",
                "app/__init__.py",
                "app/main.py",
                "app/schemas.py",
                "app/store.py",
                "tests/test_todo_api.py",
            ],
            "api_endpoints": [
                "GET /health",
                "POST /todos",
                "GET /todos",
                "GET /todos/{todo_id}",
                "PATCH /todos/{todo_id}",
                "POST /todos/{todo_id}/complete",
                "DELETE /todos/{todo_id}",
            ],
            "quality_bar": [
                "strict input validation with Pydantic",
                "clear error responses for missing items",
                "small functions and isolated repository class",
                "tests cover create, list, update, complete, and delete",
            ],
        }
        return AgentResult(self.name, "Selected a minimal FastAPI architecture with explicit files and endpoints.", plan)
