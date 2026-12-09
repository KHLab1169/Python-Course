# Examples for I1.1

## Worked example: One interface, any provider

Neither class inherits from LLMClient. A Protocol checks the shape (structural typing), so mypy accepts any object with a matching complete method. That is what lets your tests run on a fake model with no API key.

## Example 1: A golden dataset in JSONL, validated on load

Each line is one case, validated by a Pydantic model, so a malformed case is reported with its line number instead of silently producing a meaningless score. Counting tags shows the dataset's coverage at a glance; an evaluation with no edge or out-of-scope cases measures only the easy part.

## Example 2: One interface, a real provider and a fake for tests

The harness only depends on the `complete` method, so the fake and the real provider are interchangeable. The fake records prompts, which lets tests check that the harness builds them correctly, all without network calls or cost. The real class reads its key from the environment and is used only for actual evaluation runs.
