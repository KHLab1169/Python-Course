# Examples for A8.4

## Worked example: A Hypothesis round-trip property

Instead of choosing inputs, you state something that must hold for every input and Hypothesis generates hundreds of cases. When one fails, it shrinks the input to the smallest failing example. Run times vary.

## Example 1: Measuring which lines ran

This uses the standard library's `trace` module to show what `pytest --cov` reports: the tests ran the A and B paths but never the validation error or the C grade. Those MISSED lines are exactly where the next tests should go. In a project you would simply run `pytest --cov=src --cov-report=term-missing`.

## Example 2: Hypothesis finds and shrinks a bug

The property "shares always add up to the total" was tested against generated amounts and group sizes. Hypothesis found a failure and shrank it to the simplest case: 1 cent split between 2 people loses a cent. After the fix the same property passes every generated case. `derandomize` and `database=None` only make this page's output repeatable.
