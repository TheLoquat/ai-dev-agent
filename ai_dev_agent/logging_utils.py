from __future__ import annotations

from pathlib import Path

from ai_dev_agent.models import AgentResult, to_pretty_json


def write_agent_log(path: Path, request: str, results: list[AgentResult], final_report: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    sections = [
        "# AI Dev Agent Run Log",
        "",
        "## Request",
        "",
        request,
        "",
    ]
    for result in results:
        public_data = {key: value for key, value in result.data.items() if not key.startswith("_")}
        sections.extend([
            f"## {result.agent_name}",
            "",
            result.summary,
            "",
            "```json",
            to_pretty_json(public_data),
            "```",
            "",
        ])
    sections.extend([
        "## Final build report",
        "",
        "```json",
        to_pretty_json(final_report),
        "```",
        "",
    ])
    path.write_text("\n".join(sections), encoding="utf-8")
