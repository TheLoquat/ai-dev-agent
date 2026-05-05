from __future__ import annotations

from typing import Any

from ai_dev_agent.agents.base import BaseAgent
from ai_dev_agent.models import AgentResult, GeneratedFile


class DocsAgent(BaseAgent):
    name = "Docs Agent"
    role = "You are a technical writer who explains generated software clearly for reviewers."

    def run(self, context: dict[str, Any]) -> AgentResult:
        project_name = context["project_name"]
        request = context["request"]
        _ = self.complete(f"Write reviewer documentation for {project_name}")
        content = f"""# Agent Build Notes

## Original request

{request}

## Generated artifact

The pipeline generated a FastAPI Todo API with source code, tests, and local run instructions.

## Review checklist

- Product brief exists in the agent log.
- Architecture plan lists endpoints and file structure.
- Code files are generated under the selected output directory.
- Tests cover the main Todo lifecycle.
- README explains how to run the demo locally.

## Suggested evidence for submission

1. Screenshot of `pytest` passing.
2. Screenshot of `/docs` running locally.
3. Link to the GitHub repository.
4. Link or screenshot of `agent_logs/run.md`.
"""
        file = GeneratedFile("AGENT_BUILD_NOTES.md", content, "Reviewer-facing build notes")
        return AgentResult(
            self.name,
            "Generated reviewer documentation that explains the artifact and evidence checklist.",
            {"doc_files": [file.path], "_files_ref": [file]},
        )
