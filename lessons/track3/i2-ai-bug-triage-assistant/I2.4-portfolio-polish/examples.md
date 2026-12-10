# Examples for I2.4

## Worked example: Testing a FastAPI endpoint without starting a server

TestClient calls the app in-process, so endpoint tests are as fast as unit tests. The 422 status comes from Pydantic validation before your function even runs.

## Example 1: The triage endpoint with injected dependencies, tested offline

The endpoint depends on an index and a labeller instead of creating them, so the test swapped in fakes and never loaded a real index or called a paid API. The response is validated by its Pydantic model, and bad input is rejected with 422 before any work happens.

## Example 2: The results section of the README

A results table with a fixed, time-split test set, a baseline, latency and cost turns "I built an AI triage tool" into a measured claim. Stating the limitations shows the same judgement that QA work requires.
