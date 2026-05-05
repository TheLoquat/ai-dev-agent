from __future__ import annotations

from pathlib import Path

from ai_dev_agent.agents import (
    ArchitectAgent,
    CoderAgent,
    DocsAgent,
    EvaluatorAgent,
    ProductAgent,
    ReviewAgent,
    TestAgent,
)
from ai_dev_agent.logging_utils import write_agent_log
from ai_dev_agent.models import AgentResult, BuildReport, GeneratedFile, TaskSpec
from ai_dev_agent.providers import MockLLMProvider
from ai_dev_agent.providers.base import LLMProvider
from ai_dev_agent.utils.file_writer import FileWriter


class DevAgentPipeline:
    """Orchestrates the multi-agent software generation workflow."""

    def __init__(self, provider: LLMProvider | None = None) -> None:
        self.provider = provider or MockLLMProvider()
        self.product_agent = ProductAgent(self.provider)
        self.architect_agent = ArchitectAgent(self.provider)
        self.coder_agent = CoderAgent(self.provider)
        self.test_agent = TestAgent(self.provider)
        self.review_agent = ReviewAgent(self.provider)
        self.docs_agent = DocsAgent(self.provider)
        self.evaluator_agent = EvaluatorAgent(self.provider)

    def run(self, spec: TaskSpec) -> BuildReport:
        spec.validate()
        results: list[AgentResult] = []

        product = self.product_agent.run({"request": spec.request})
        results.append(product)

        architecture = self.architect_agent.run(
            {
                "request": spec.request,
                "project_name": spec.project_name,
                "product": product.data,
            }
        )
        results.append(architecture)

        code = self.coder_agent.run(
            {
                "request": spec.request,
                "project_name": spec.project_name,
                "product": product.data,
                "architecture": architecture.data,
            }
        )
        results.append(code)
        code_files = self._extract_files(code)

        tests = self.test_agent.run({"request": spec.request, "files": code_files})
        results.append(tests)
        test_files = self._extract_files(tests)

        files = code_files + test_files
        review = self.review_agent.run({"files": files})
        results.append(review)

        docs = self.docs_agent.run(
            {
                "request": spec.request,
                "project_name": spec.project_name,
                "files": files,
                "review": review.data,
            }
        )
        results.append(docs)
        doc_files = self._extract_files(docs)
        files.extend(doc_files)

        evaluation = self.evaluator_agent.run({"files": files, "review": review.data})
        results.append(evaluation)

        output_dir = Path(spec.output_dir)
        writer = FileWriter(output_dir)
        written = writer.write_files(files)
        log_path = output_dir / "agent_logs" / "run.md"

        report = BuildReport(
            project_name=spec.project_name,
            output_dir=str(output_dir),
            generated_files=written,
            log_path=str(log_path),
            scorecard=evaluation.data,
        )
        write_agent_log(log_path, spec.request, results, report.to_dict())
        return report

    @staticmethod
    def _extract_files(result: AgentResult) -> list[GeneratedFile]:
        files = result.data.get("_files_ref", [])
        return [file for file in files if isinstance(file, GeneratedFile)]
