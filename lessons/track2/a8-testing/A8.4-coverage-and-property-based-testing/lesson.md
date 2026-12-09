# Coverage and property-based testing

pytest-cov, reading missing lines, Hypothesis strategies and shrinking.

## Idea

**Coverage** measures which lines (and branches) your tests actually ran. `pytest --cov=mypackage --cov-report=term-missing` (with the `pytest-cov` plugin) prints a percentage per file and the line numbers never executed. Those missing lines are the useful part: each is a path no test has tried, often an error branch. Coverage shows what is **untested**, not what is correct: 100% coverage with weak asserts proves little, so treat it as a map, not a score.

Example-based tests check the cases you thought of. **Property-based testing** with **Hypothesis** checks cases you did not. Instead of specific inputs, you state a **property** that must hold for all inputs ("decoding an encoded string gives the original back", "sorting twice equals sorting once", "the total never changes when splitting a bill") and describe the inputs with **strategies** (`st.text()`, `st.integers(min_value=1)`, `st.lists(...)`). Hypothesis then generates hundreds of inputs, including nasty edge cases: empty strings, huge numbers, unusual Unicode.

When it finds a failure, Hypothesis **shrinks** it: it simplifies the failing input step by step until it finds a minimal example, often something like `""` or `[0, 0]`, which makes the bug obvious. It also remembers failures and replays them on the next run.

## How

- `pip install pytest-cov`; `pytest --cov=src --cov-report=term-missing`; add `--cov-branch` for branches.
- Read the "Missing" column; write tests for important missing paths.
- `pip install hypothesis`; `@given(st.text())` above a test function.
- Common properties: round trips, invariants (totals preserved), idempotence, comparison with a simple reference implementation.
- Strategies: `integers`, `floats(allow_nan=False)`, `text`, `lists`, `dictionaries`, `builds`.

## Common mistakes

**Chasing 100% coverage as a goal.** Cover the important paths with meaningful asserts instead.

**Ignoring the Missing column.** It lists your untested error handling.

**Properties that restate the implementation.** Test a different truth: round trips, invariants or a simple reference version.

## Key points

- Coverage shows untested lines; read the missing ones.
- Hypothesis tests properties over generated inputs.
- Good properties: round trips, invariants, idempotence, reference implementations.
- Shrinking turns a failure into a minimal, obvious example.
