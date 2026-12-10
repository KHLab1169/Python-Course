# Recap: AI bug triage assistant

## Summary

- Collected labelled bug reports from the GitHub API with paging, and kept an offline sample for tests.
- Cleaned report text and split by date so evaluation matches how triage works in real life.
- Found duplicates with vector similarity behind a pluggable embedder interface, measured with recall at k and MRR.
- Trained a TF-IDF and logistic regression baseline and compared it fairly with zero-shot LLM labelling.
- Made LLM output safe with Pydantic validation, retries and a non-AI fallback, and served everything through FastAPI and a CLI.

## Functions

| Call | What it does |
| --- | --- |
| httpx + MockTransport | GitHub API client with paging, tested offline |
| re | Cleaning templates, code blocks and links out of report text |
| TfidfVectorizer | Turning reports into vectors for similarity and classification |
| NumPy matrix product | Cosine similarity against every stored report at once |
| sentence-transformers (optional) | Semantic embeddings behind the same interface |
| LogisticRegression, Pipeline | Component and severity baseline classifiers |
| classification_report, confusion_matrix | Per-label evaluation |
| Pydantic | Validating LLM JSON and API request and response bodies |
| typing.Protocol | One LLMClient interface with a fake and a real provider |
| Anthropic SDK | Real model for drafts and zero-shot labels |
| FastAPI + TestClient | Serving and testing the /triage endpoint |

## Next

The test-writing agent goes one step further: instead of one model call per report, the model calls tools in a loop and checks its own work.

## Explore further

- Run the whole pipeline on a large open-source project and publish the evaluation table.
- Install the SBERT backend and compare it with TF-IDF on the same duplicates.
- Add a GitHub App or Action that comments suggested duplicates on new issues.
- Track drift: rerun the evaluation monthly and alert when accuracy drops.
- Let triagers accept or reject suggestions and use that feedback to retrain.

## Repository

bug-triage-ai

## For your CV

- Built an AI bug triage assistant (Python, scikit-learn, FastAPI, LLM API) that flags duplicate reports with [0.00] recall@5 and suggests component and severity, evaluated on [N] real GitHub issues.
- Designed schema-validated LLM output with retries and a non-AI fallback, and benchmarked zero-shot LLM labelling against a trained baseline on accuracy, cost and latency.
