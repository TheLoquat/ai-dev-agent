from __future__ import annotations

import argparse
import sys
from pathlib import Path

from ai_dev_agent.models import TaskSpec, to_pretty_json
from ai_dev_agent.pipeline import DevAgentPipeline
from ai_dev_agent.providers import MockLLMProvider
from ai_dev_agent.providers.openai_provider import OpenAICompatibleProvider


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ai-dev-agent",
        description="Generate a small runnable software project with a reviewable multi-agent workflow.",
    )
    parser.add_argument("request", nargs="?", help="Natural-language software request")
    parser.add_argument("--from-file", dest="from_file", help="Read the request from a text file")
    parser.add_argument("--project-name", default="generated_app", help="Folder-safe generated project name")
    parser.add_argument("--output", default="generated_projects/generated_app", help="Output directory")
    parser.add_argument(
        "--provider",
        choices=["mock", "openai-compatible"],
        default="mock",
        help="LLM provider. Mock mode runs without API keys.",
    )
    parser.add_argument("--json", action="store_true", help="Print final report as JSON")
    return parser


def load_request(args: argparse.Namespace) -> str:
    if args.from_file:
        return Path(args.from_file).read_text(encoding="utf-8").strip()
    if args.request:
        return args.request.strip()
    raise SystemExit("Provide a request argument or --from-file")


def create_provider(name: str):
    if name == "mock":
        return MockLLMProvider()
    if name == "openai-compatible":
        return OpenAICompatibleProvider()
    raise ValueError(f"Unknown provider: {name}")


def main(argv: list[str] | None = None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)
    request = load_request(args)
    provider = create_provider(args.provider)
    spec = TaskSpec(
        request=request,
        project_name=args.project_name,
        output_dir=args.output,
        provider_name=args.provider,
    )
    pipeline = DevAgentPipeline(provider=provider)
    try:
        report = pipeline.run(spec)
    except Exception as exc:
        print(f"Generation failed: {exc}", file=sys.stderr)
        raise SystemExit(1) from exc

    if args.json:
        print(to_pretty_json(report.to_dict()))
    else:
        print(f"Generated project: {report.output_dir}")
        print(f"Agent log: {report.log_path}")
        print(f"Files written: {len(report.generated_files)}")
        print("Run tests inside the generated project with: pytest")


if __name__ == "__main__":
    main()
