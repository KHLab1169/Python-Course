# --- README.md ---
# rag-evalbench

Regression testing for chatbots and RAG systems: golden datasets, scored answers, an LLM judge with validated output, and a CI gate that fails when quality drops.

```text
Prompt v2 against the v1 baseline
worse      ret-01: source
...
REGRESSION source: 0.800 -> 0.200 (-0.600)
gate: FAIL
```

## Why
Changing a prompt, a model or a retrieval setting can quietly make answers worse. This harness treats that like any other regression: measure against a reviewed baseline and fail the build.

## What it measures
| Metric | How | Cost |
|---|---|---|
| facts | key facts found in the answer | free |
| source | expected document cited | free |
| refusal | refuses exactly when it should | free |
| length | stays under a word limit | free |
| judge, grounded | LLM grader with a rubric, JSON validated by Pydantic, retries | model calls |

## Quick start
```bash
pip install -e ".[dev]"
python examples/demo.py          # offline, uses a scripted fake model
EVALBENCH_PROVIDER=anthropic ANTHROPIC_API_KEY=... python examples/demo.py
```

## Use it on your own system
Write a function `question -> Answer(text, sources, context)`, add cases to `data/golden.jsonl`, run the suite, review the report, and commit `runs/baseline.json`. CI then compares every change with it.

## Design notes
- One `LLMClient` protocol; every test runs on `FakeLLM`, no API key needed
- Responses cached by a SHA-256 key of model, prompt and settings
- Baselines are updated on purpose, in a reviewed commit, never automatically

# --- .github/workflows/eval.yml ---
name: eval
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
      - run: ruff check . && mypy src && pytest -q
      - run: python examples/demo.py || true     # the demo fails its gate on purpose
      - uses: actions/upload-artifact@v4
        with:
          name: eval-report
          path: runs/report.html

# --- CV bullets ---
- Built rag-evalbench, a Python evaluation harness for LLM and RAG systems (golden datasets, deterministic metrics, Pydantic-validated LLM-as-judge, response caching) that runs in CI and fails builds on quality regressions.
- Applied QA practice to AI: baseline comparison gates, per-case HTML reports and an offline test suite on a scripted model; caught a citation regression of [N] points that a manual check missed.