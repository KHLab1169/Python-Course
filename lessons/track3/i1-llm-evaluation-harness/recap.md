# Recap: LLM evaluation harness

## Summary

- A golden dataset is a test plan for an AI system: questions, the key facts a correct answer needs, the source, and cases where it should refuse.
- A small Protocol hides every provider, so all tests run on a scripted fake and real models are one environment variable away.
- Deterministic metrics come first; an LLM judge adds grading power only when its output is validated and retried.
- A saved baseline plus a tolerance turns evaluation into a CI gate that fails on regressions.
- Caching and HTML reports make evaluation cheap to rerun and easy to act on.

## Functions

| Call | What it does |
| --- | --- |
| typing.Protocol | One interface for real and fake models |
| pydantic BaseModel, Field, model_validator | Validate the dataset and the judge's JSON verdicts |
| json, JSONL | Store golden cases and saved runs |
| hashlib.sha256, os.replace | Response cache keys and atomic writes |
| html.escape | Safe HTML reports from untrusted model output |
| sklearn TfidfVectorizer, cosine_similarity | Retrieval for the demo RAG bot |
| argparse | The evalbench-gate command |
| pytest monkeypatch | Test the provider adapter without the network |
| anthropic SDK (optional) | Real model behind the same interface |
| GitHub Actions artifacts | Publish the HTML report on every pull request |

## Next

The next project, the AI bug triage assistant, uses embeddings and classifiers on real bug reports, measured with the same discipline.

## Explore further

- Measure judge agreement: grade 30 answers yourself and compute how often the judge agrees with you.
- Run each case several times at temperature above 0 and report the variance, not just the mean.
- Add retrieval metrics (was the right chunk retrieved?) separate from answer metrics.
- Point the harness at the RAG system from a real project and track scores per release.

## Repository

rag-evalbench

## For your CV

- Built rag-evalbench, a Python evaluation harness for LLM and RAG systems (golden datasets, deterministic metrics, Pydantic-validated LLM-as-judge, caching) that fails CI builds on quality regressions.
- Applied QA practice to AI systems: baseline gates, per-case HTML reports and an offline test suite on a scripted model; caught a [N]-point citation regression before release.
