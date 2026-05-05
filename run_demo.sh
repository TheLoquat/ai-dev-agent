#!/usr/bin/env bash
set -euo pipefail
python -m ai_dev_agent --from-file examples/sample_request.txt --output generated_projects/todo_api_demo_from_cli --project-name todo_api_demo_from_cli
