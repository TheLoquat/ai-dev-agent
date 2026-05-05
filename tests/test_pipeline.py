from pathlib import Path

from ai_dev_agent import DevAgentPipeline
from ai_dev_agent.models import TaskSpec


def test_pipeline_generates_expected_files(tmp_path: Path) -> None:
    output = tmp_path / "demo"
    spec = TaskSpec(
        request="Build a FastAPI todo API with tests",
        project_name="demo",
        output_dir=str(output),
    )
    report = DevAgentPipeline().run(spec)

    expected = {
        "README.md",
        "requirements.txt",
        "pyproject.toml",
        "app/__init__.py",
        "app/main.py",
        "app/schemas.py",
        "app/store.py",
        "tests/test_todo_api.py",
        "AGENT_BUILD_NOTES.md",
    }
    assert expected.issubset(set(report.generated_files))
    assert (output / "agent_logs" / "run.md").exists()
    assert report.scorecard["demo_readiness"] >= 90


def test_task_spec_rejects_empty_request(tmp_path: Path) -> None:
    spec = TaskSpec(request="", output_dir=str(tmp_path / "demo"))
    try:
        DevAgentPipeline().run(spec)
    except ValueError as exc:
        assert "request" in str(exc)
    else:
        raise AssertionError("Expected ValueError")
