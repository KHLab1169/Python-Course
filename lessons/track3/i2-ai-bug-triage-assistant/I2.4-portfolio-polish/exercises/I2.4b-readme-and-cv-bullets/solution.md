# --- README.md ---
# bug-triage-ai

Suggests duplicates, component and severity for new bug reports, and drafts clean repro steps.
Built and evaluated on [N] closed issues from [owner/repo].

| Task | Method | Result on held-out reports |
|---|---|---|
| Duplicate detection | TF-IDF nearest neighbours | recall@5 [0.00], MRR [0.00] |
| Component | TF-IDF + logistic regression | accuracy [0.00] |
| Component | Zero-shot LLM | accuracy [0.00], [n] invalid replies |
| Severity | TF-IDF + logistic regression | accuracy [0.00] |

## Quick start

```bash
pip install -e ".[dev]"
python -m triage.fetch owner/repo --out data/issues.json   # or --offline for the sample
python -m triage.cli "Uploads over 2 GB time out" --data data/issues.json
uvicorn triage.service:create_app --factory --reload        # POST /triage
```

Set `TRIAGE_LLM=anthropic` and `ANTHROPIC_API_KEY` to use a real model for drafts and zero-shot labels.
Without them every LLM step uses a scripted fake, so tests never need a key.

## How it works

```mermaid
flowchart LR
  A[GitHub issues] --> B[clean + split by date]
  B --> C[embed: TF-IDF or SBERT]
  C --> D[nearest neighbours: duplicates]
  B --> E[classifiers: component, severity]
  B --> F[LLM draft, validated with Pydantic]
  D & E & F --> G[FastAPI /triage and CLI]
```

## Evaluation

- Train on older issues, test on newer ones, as triage happens in real life.
- Duplicates: rank of the true original among earlier reports.
- Labels: accuracy, per-class precision and recall, confusion matrix.

## Limitations

- Labels are only as good as the project's labelling habits.
- TF-IDF misses synonyms ("log in" vs "sign in"); the SBERT backend helps.
- Small test sets give noisy numbers; the table states the sample size.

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
      - run: pytest -q

# --- CV.txt ---
- Built an AI bug triage assistant (Python, scikit-learn, FastAPI, LLM API) that flags likely duplicate reports with [0.00] recall@5 and suggests component and severity, evaluated on [N] real GitHub issues with a date-based split.
- Designed LLM output validation with Pydantic schemas, retries and a non-AI fallback, cutting invalid model responses reaching users to [0]%, and compared zero-shot LLM labelling against a trained baseline on accuracy, cost and latency.
