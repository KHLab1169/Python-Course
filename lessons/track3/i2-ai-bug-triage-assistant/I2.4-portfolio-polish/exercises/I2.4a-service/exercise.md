# Service

Expose triage as a CLI and a small FastAPI endpoint, tested with the test client.

## Hints

- Wrap the pieces in one Triage class that builds the duplicate index and the two classifiers once at startup, with an analyze(title, body) method.
- Make a create_app(triage) factory so tests can pass in a Triage built from the sample data. Add POST /triage and GET /health.
- The CLI should call the same analyze method and print JSON, so the web and command-line paths never drift apart.

## Explanation

Building the index and models once in Triage keeps requests fast, and the app factory lets tests inject exactly the data they expect. The CLI and the API both call analyze, so there is one code path to test. A common mistake is training models at import time in the API module, which makes every test and every worker slow and hard to configure.

## Checklist

- Expose triage as a CLI and a small FastAPI endpoint, tested with the test client
- The index and models are built once at startup, not on every request
- Tests pass their own Triage into create_app, and check POST /triage and GET /health
- pytest passes on a fresh clone
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
