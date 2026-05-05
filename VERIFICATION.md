# Verification

This project was checked in the sandbox before packaging.

## Framework tests

```bash
cd ai-dev-agent
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 pytest
```

Result:

```text
4 passed
```

## Generated demo tests

```bash
cd ai-dev-agent/generated_projects/todo_api_demo
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 pytest
```

Result:

```text
3 passed
```

`PYTEST_DISABLE_PLUGIN_AUTOLOAD=1` is used here only to avoid unrelated globally installed pytest plugins in shared environments. On a normal local virtual environment, `pytest` is enough.
