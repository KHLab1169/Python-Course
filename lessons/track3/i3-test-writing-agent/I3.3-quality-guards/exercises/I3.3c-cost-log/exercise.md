# Cost log

Log steps, tokens and estimated cost for each run.

## Hints

- Record one line per step: step number, tools called, input and output tokens, and seconds since the previous step.
- Keep prices out of the code: a dict of model name to dollars per million input and output tokens, overridable from an environment variable, with clearly labelled example values.
- Expose an on_step method with the same signature the agent's callback uses, write each step as a JSON line, and finish with a one-line summary.

## Explanation

Token counts come from the provider's usage field on each reply, so the log is exact even though the price is an estimate. Prices live in configuration because they change and differ by provider; the example rates are placeholders, not real prices. JSON lines append cheaply and load straight into pandas for the benchmark. A common mistake is estimating tokens from text length, which can be off by a large factor for code.

## Checklist

- Log steps, tokens and estimated cost for each run
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
- pytest passes on a fresh clone
