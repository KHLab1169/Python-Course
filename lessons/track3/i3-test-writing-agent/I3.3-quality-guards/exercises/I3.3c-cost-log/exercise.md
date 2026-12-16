# Cost log

Log steps, tokens and estimated cost for each run.

Write a class `RunLog(model, path=None, prices=None)`: path is the file for the JSON lines, and prices maps a model name to its dollars per million input and output tokens, such as {"my-model": (3.0, 15.0)}. Its `on_step(step, reply)` logs one step (a reply has tool_calls, input_tokens and output_tokens), and `cost()` returns the estimated dollars so far.

## Hints

- Record one line per step: step number, tools called, input and output tokens, and seconds since the previous step.
- Keep prices out of the code: a dict of model name to dollars per million input and output tokens, overridable from an environment variable, with clearly labelled example values.
- Expose an on_step method with the same signature the agent's callback uses, write each step as a JSON line, and finish with a one-line summary.

## Explanation

Token counts come from the provider's usage field on each reply, so the log is exact even though the price is an estimate. Prices live in configuration because they change and differ by provider; the example rates are placeholders, not real prices. JSON lines append cheaply and load straight into pandas for the benchmark. A common mistake is estimating tokens from text length, which can be off by a large factor for code.

## Checklist

- Log steps, tokens and estimated cost for each run
- Token counts come from the provider's usage field
- Prices are configurable, and the cost is labelled as an estimate
- pytest passes on a fresh clone
- The code is split into functions with clear names, and has no leftover debug prints
