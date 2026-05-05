from pathlib import Path

import pytest

from ai_dev_agent.models import GeneratedFile
from ai_dev_agent.utils.file_writer import FileWriter


def test_file_writer_rejects_parent_traversal(tmp_path: Path) -> None:
    writer = FileWriter(tmp_path)
    with pytest.raises(ValueError):
        writer.write_files([GeneratedFile("../escape.txt", "bad")])


def test_file_writer_writes_nested_file(tmp_path: Path) -> None:
    writer = FileWriter(tmp_path)
    written = writer.write_files([GeneratedFile("app/main.py", "print('ok')\n")])
    assert written == ["app/main.py"]
    assert (tmp_path / "app" / "main.py").read_text(encoding="utf-8") == "print('ok')\n"
