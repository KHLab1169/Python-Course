# Quality guards

Make sure generated tests are worth keeping.

## Idea

An agent optimising for coverage will happily produce tests that are worth nothing: tests that call functions without asserting anything, `assert True`, assertions that restate whatever the code currently returns (locking in bugs), or tests that only pass because they mock everything. **Quality guards** reject such tests before they are kept.

Static guards read the test file with the **`ast`** module, which parses Python into a tree without running it: every test function must contain at least one meaningful `assert` (not `assert True` or a constant), must not use forbidden constructs (network calls, `time.sleep`, writing outside `tmp_path`), and must have a descriptive name. Dynamic guards run the tests: they must pass **several times in a row** (flaky tests are rejected) and in **random order**.

The strongest guard is **mutation testing**: deliberately introduce small bugs into the code under test (change `>` to `>=`, `+` to `-`, a constant 5 to 6) and check that at least one test fails for each **mutant**. A test suite that still passes when the code is wrong is not testing it. The share of mutants caught, the **mutation score**, is a far better quality measure than coverage, and tools like `mutmut` automate it. Report both numbers for every module the agent tests.

## How

- `ast.parse(source)`; walk `FunctionDef` nodes named `test_*`; require a non-constant `assert` or `pytest.raises`.
- Reject forbidden calls (`requests`, `socket`, `time.sleep`, `os.system`).
- Run the suite 3× and in random order; reject flaky tests.
- Mutation testing: flip operators and constants; mutation score = mutants killed / total.
- Keep only tests that pass the guards; report coverage and mutation score.

## Common mistakes

**Judging generated tests by coverage alone.** Assertion-free tests reach 100%. Add guards.

**Keeping flaky tests.** They erode trust in the suite. Run several times, in random order.

**Never running mutation testing.** Coverage says code ran, not that tests would catch a bug.

## Key points

- Static guards with `ast`: meaningful assertions, no forbidden calls.
- Dynamic guards: repeated and random-order runs.
- Mutation testing measures whether tests catch real bugs.
- Report coverage and mutation score together.
