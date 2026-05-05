# Architecture

AI Dev Agent uses a linear multi-agent pipeline. The pipeline is intentionally simple because reviewability is more important than hidden complexity for this demo.

## Core components

- `TaskSpec`: captures the user request, project name, output path, and provider.
- `LLMProvider`: a tiny interface for future model integrations.
- `BaseAgent`: common interface for all agents.
- `DevAgentPipeline`: orchestrates agent order, file writing, and log generation.
- `FileWriter`: prevents absolute paths and parent traversal when writing generated files.

## Agent handoff contract

Every agent returns an `AgentResult` with:

- `agent_name`
- `summary`
- structured `data`
- timestamp

This makes logs easy to inspect and keeps each step auditable.

## Why mock mode matters

Reviewers often do not want to configure API keys just to validate a submission. Mock mode makes the repository runnable offline while preserving the same provider interface that a real LLM integration would use.

## Extension ideas

1. Add real provider adapters for multiple model APIs.
2. Add a planner that chooses between FastAPI, CLI, and data-analysis project templates.
3. Add sandboxed test execution for generated projects.
4. Add GitHub issue ingestion to generate implementation plans from existing issues.
5. Add an HTML report with screenshots and execution traces.
