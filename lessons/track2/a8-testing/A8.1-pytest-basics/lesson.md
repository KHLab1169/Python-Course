# pytest basics

Test discovery, assert rewriting, raises, markers and parametrize.

## Idea

**pytest** is the standard testing tool for Python. Tests are plain functions whose names start with `test_`, in files named `test_*.py`; pytest **discovers** them automatically when you run `pytest` in the project folder. Checks are plain `assert` statements: pytest **rewrites** them so that a failure shows the values on both sides, and even a diff for lists, dicts and long strings, without special assertion methods.

`pytest.raises(ValueError, match="empty")` checks that code raises the right exception with the right message. **Parametrize** runs one test with many inputs: `@pytest.mark.parametrize("text, expected", [...])` turns a table of cases into separate tests, each reported on its own, which is far better than a loop inside one test that stops at the first failure.

**Markers** label tests: `@pytest.mark.skip(reason=...)`, `skipif(condition, ...)`, `xfail` for known bugs, and your own markers (like `slow`) that can be selected or excluded with `-m`. Useful command-line options: `-q` for quiet output, `-x` to stop at the first failure, `-k name` to run tests matching a name, and `--lf` to rerun only the last failures.

## How

- Files `test_*.py`, functions `test_*`; run `pytest` (or `pytest -q path`).
- Plain `assert`; failures show both values.
- `with pytest.raises(ValueError, match="regex"):` for errors.
- `@pytest.mark.parametrize("a, b, expected", [(1, 2, 3), ...], ids=[...])`.
- Markers: `skip`, `skipif`, `xfail`, custom ones registered in `pyproject.toml`.
- Options: `-x`, `-k expr`, `-m marker`, `--lf`, `-v`.

## Common mistakes

**Loops inside one test for many cases.** The first failure hides the rest. Use parametrize.

**`pytest.raises` without `match`.** Any ValueError passes, even the wrong one. Check the message.

**Test files or functions without the `test_` prefix.** pytest silently ignores them.

## Key points

- pytest finds `test_*` functions and uses plain `assert` with detailed failure output.
- `pytest.raises(..., match=...)` checks errors and their messages.
- Parametrize turns a table of cases into separate tests.
- Markers and options (`-x`, `-k`, `-m`, `--lf`) control what runs.
