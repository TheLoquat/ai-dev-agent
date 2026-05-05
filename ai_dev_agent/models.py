from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


@dataclass(frozen=True)
class TaskSpec:
    """User request and generation options."""

    request: str
    project_name: str = "generated_app"
    output_dir: str = "generated_projects/generated_app"
    provider_name: str = "mock"

    def validate(self) -> None:
        if not self.request.strip():
            raise ValueError("request must not be empty")
        if not self.project_name.strip():
            raise ValueError("project_name must not be empty")
        if any(ch in self.project_name for ch in " /\\:;"):
            raise ValueError("project_name should be a simple folder-safe name")


@dataclass(frozen=True)
class AgentResult:
    agent_name: str
    summary: str
    data: dict[str, Any]
    created_at: str = field(default_factory=utc_now_iso)

    def to_markdown(self) -> str:
        lines = [f"## {self.agent_name}", "", self.summary, "", "```json"]
        lines.append(to_pretty_json(self.data))
        lines.extend(["```", ""])
        return "\n".join(lines)


@dataclass(frozen=True)
class GeneratedFile:
    path: str
    content: str
    description: str = ""

    def normalized_path(self) -> Path:
        path = Path(self.path)
        if path.is_absolute() or ".." in path.parts:
            raise ValueError(f"unsafe generated path: {self.path}")
        return path


@dataclass(frozen=True)
class BuildReport:
    project_name: str
    output_dir: str
    generated_files: list[str]
    log_path: str
    scorecard: dict[str, Any]
    created_at: str = field(default_factory=utc_now_iso)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def to_pretty_json(data: Any) -> str:
    import json

    return json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True)
