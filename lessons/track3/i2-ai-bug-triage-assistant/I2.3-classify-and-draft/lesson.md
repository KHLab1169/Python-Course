# Classify and draft

Suggest component and severity, and turn messy reports into structured repro steps.

## Idea

The assistant's second job is to **classify** a report (component and severity) and to **draft structured repro steps** from a messy description. A language model can do both well, but its output feeds other systems, so it must be **structured and validated**, never free text that code tries to interpret.

Define the output as a Pydantic model: `component: Literal["auth", "sync", "ui", "editor"]`, `severity: Literal["S1", "S2", "S3", "S4"]`, `steps: list[str]` with at least one item, `expected` and `actual` strings, and a `confidence` between 0 and 1. Put the allowed values and their meanings in the prompt ("S1: data loss or crash for many users..."), add two or three **few-shot examples** taken from the training set, and ask for JSON only. Validate every response; on failure, retry once with the validation error; if it still fails, return "needs human triage" rather than guessing.

Evaluate against the labelled test set: **accuracy** per field, a **confusion matrix** for severity (confusing S1 with S2 is less bad than S1 with S4), and how calibrated the confidence is. A cheap **baseline** first (keyword rules or a TF-IDF classifier) tells you whether the model is worth its cost. Keep the human in charge: suggestions with confidence and an easy way to correct them, never automatic changes.

## How

- Output schema with `Literal` choices and constraints; validate every reply.
- Prompt: label definitions, few-shot examples from training data, JSON only.
- One corrective retry; then fall back to "needs human triage".
- Evaluate: accuracy per field, severity confusion matrix, confidence calibration.
- Compare with a cheap baseline; keep humans in control.

## Common mistakes

**Parsing free-text model output with string tricks.** Define a schema and validate.

**Guessing when validation fails.** Fall back to a human.

**No baseline.** You cannot tell whether the model is worth its cost.

## Key points

- Structured output: Pydantic schema with Literal choices, validated every time.
- Label definitions and few-shot examples in the prompt; one retry, then human fallback.
- Evaluate per field, with a confusion matrix for ordered labels like severity.
- Compare with a cheap baseline; suggestions, not automatic changes.
