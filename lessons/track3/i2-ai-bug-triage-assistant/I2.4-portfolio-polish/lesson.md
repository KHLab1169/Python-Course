# Portfolio polish

Package it so others can try it.

## Idea

Polish means packaging the assistant so others can try it in minutes, and showing evidence that it works. A small **FastAPI service** is a natural interface: `POST /triage` takes a title and body and returns duplicate candidates with scores, a suggested component and severity with confidence, and drafted steps. Pydantic models define the request and response, so the generated `/docs` page doubles as a playground. A minimal web page or a CLI (`triage "Crash on save..."`) makes demos easy.

Build it for **testability**: the model client and the duplicate index are dependencies, overridden in tests with the fake model and a tiny in-memory index, so the API tests run offline in CI. Ship a **Docker image** with the index built from public data, and a `docker run` line in the README.

The README tells the story with numbers: the dataset (source, size, time split), the method (TF-IDF vs embeddings for duplicates, LLM vs baseline for labels), the **results table** (recall@5 for duplicates, accuracy and confusion matrix for severity, cost per report), the limitations (English only, labels from one project's conventions), and a short screencast. That evidence, more than the code, is what makes the project convincing.

## How

- `POST /triage` with Pydantic request/response models; `/docs` as a playground.
- Model client and index injected with `Depends`; overridden in tests.
- API tests with `TestClient` and the fake model; run in CI.
- Docker image with a prebuilt index; one `docker run` command.
- README: dataset, method, results table, cost, limitations, demo.

## Common mistakes

**Demos that need API keys to run at all.** Ship a fake mode so anyone can try it.

**Untested service code because the model is "external".** Inject dependencies and fake them.

**A README without numbers.** Show results on a held-out set, with a baseline and cost.

## Key points

- A FastAPI service with typed request/response models and `/docs`.
- Inject the model and index; fake them in offline tests.
- Docker image for one-command demos.
- README with dataset, method, results, cost and limitations.
