# Examples for A8B.1

## Worked example: One table with ids, and an expected failure

Each row became its own test, named by its id, so the report reads like a list of rules. The row wrapped in `pytest.param(..., marks=pytest.mark.xfail(...))` ran and failed as expected (`XFAIL`) without failing the run; when the bug is fixed it will show as `XPASS`.

## Example 1: Stacked tables and a parametrized fixture

The two stacked decorators made every combination of size and colour (2 × 2 = 4 tests). The `store` fixture has two params, so each of the two store tests ran once per store: one test function, checked against both implementations.
