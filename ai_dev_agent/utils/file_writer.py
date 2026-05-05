from __future__ import annotations

from pathlib import Path

from ai_dev_agent.models import GeneratedFile


class FileWriter:
    """Safely writes generated files under a root directory."""

    def __init__(self, root: Path) -> None:
        self.root = root

    def write_files(self, files: list[GeneratedFile]) -> list[str]:
        written: list[str] = []
        self.root.mkdir(parents=True, exist_ok=True)
        for file in files:
            relative = file.normalized_path()
            destination = self.root / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(file.content, encoding="utf-8")
            written.append(str(relative))
        return written
