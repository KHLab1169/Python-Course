# --- README.md ---
# testpilot-agent

An LLM agent that reads a Python module, writes pytest tests, runs them, reads coverage and keeps
improving until it reaches a target. Every run is scored on coverage **and** mutation score.

| Module | Stop reason | Coverage | Mutation score | Steps | Est. cost |
|---|---|---|---|---|---|
| [module] | [target_reached] | [0]% | [0]% | [0] | $[0.00] |

Model: [model name], run on [date]. Reproduce with `python -m testpilot.bench`.

## How it works

```mermaid
flowchart LR
  M[Model] -- tool calls --> T[ToolBox: read_file, write_test, run_tests, get_coverage]
  T -- guard rejects weak tests --> M
  T --> R[pytest + coverage in a temp copy]
  R -- counts, missed lines and branches --> M
  M -- target reached, budget or step limit --> S[Stop with a reason]
  S --> X[Mutation tester scores the tests]
```

## Quick start

```bash
pip install -e ".[dev]"
export ANTHROPIC_API_KEY=...          # without it, the demo uses a scripted model
python -m testpilot.bench
```

## Safety

- Tests run in a temporary copy of the project, with a timeout and only PATH and PYTHONPATH set.
- The agent can only read files inside the project and write `tests/test_*.py`.
- Weak tests (no assertions, constant assertions, duplicate names) are rejected before writing.
- This limits damage but is not a sandbox: run it in a container for code you do not trust.

## Testing

The full loop is tested with a scripted model, real files, real pytest and real coverage, so CI
needs no API key: `pytest -q`.

# --- .github/workflows/ci.yml ---
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install -e ".[dev]"
      - run: ruff check .
      - run: mypy testpilot
      - run: pytest -q

# --- CV.txt ---
- Built an LLM agent (Python, Anthropic tool use, pytest, coverage.py) that writes and iterates on unit tests until a coverage target is met, reaching [0]% coverage and [0]% mutation score across [N] modules at about $[0.00] per module.
- Designed guardrails for agent-generated code: sandboxed test runs with timeouts, AST checks that reject assertion-free tests, mutation testing to verify test quality, and token and cost logging per run.
