# Markers and choosing what runs

Sort a suite into tiers with registered markers, run only the tier you need with -m, -k and node ids, catch typos with --strict-markers, keep pytest's settings in pyproject.toml, and make expected failures fail loudly once the bug is fixed.

## Idea

A small suite runs in a second, so you run all of it. A real one has fast unit tests, slower tests that touch a database, and a few that need the network. Running everything on every save wastes minutes; running nothing because it's slow is worse. **Markers** let you label tests and choose which labels to run.

**Register every marker.** `@pytest.mark.slow` works without being declared, but pytest then can't tell `slow` from a typo such as `slwo`, and a test with the typo quietly runs in the fast tier. List your markers in `pyproject.toml` under `[tool.pytest.ini_options]`, with a description each, and add `--strict-markers` to `addopts`: an unknown marker then stops the run with an error. `pytest --markers` lists them.

**Choose by marker, name or node id.** `-m "not slow and not network"` runs the fast tier; `-m slow` runs only the slow one. `-k "parse and not json"` matches test names. A node id such as `tests/test_api.py::test_login[bad password]` runs one test or one case. After a failure, `--lf` reruns only the tests that failed last time and `--ff` runs them first, then the rest.

**Keep the settings in one place.** `addopts` holds the options every run needs (`--strict-markers`, `-ra` for a summary of skips and xfails), and `testpaths = ["tests"]` stops pytest from searching your whole project. Options typed on the command line come after `addopts`, so a later `-m` wins.

**skipif and xfail say why.** `@pytest.mark.skipif(sys.platform == "win32", reason="uses fork")` skips where a test can't run. `@pytest.mark.xfail(reason="bug 12", raises=ZeroDivisionError)` records a known bug: the test runs, and only that error counts as the expected failure. With `strict=True` (or `xfail_strict = true` in the settings), a test that unexpectedly passes **fails the run**, so a fixed bug doesn't leave a stale mark behind.

## How

- `[tool.pytest.ini_options]` in `pyproject.toml`: `markers = ["slow: takes over a second", ...]`, `addopts = "--strict-markers -ra"`, `testpaths = ["tests"]`.
- `@pytest.mark.slow` on a test, or `pytestmark = pytest.mark.network` at the top of a file for all its tests.
- `pytest -m "not slow"`, `pytest -k login`, `pytest path::test_name[case id]`.
- `pytest --lf` (last failed only), `pytest --ff` (failed first), `pytest --markers` (list markers).
- `@pytest.mark.skipif(condition, reason="...")`; `@pytest.mark.xfail(reason="...", raises=SomeError, strict=True)`.
- `xfail_strict = true` in the settings makes every xfail strict.

## Common mistakes

**Markers that aren't registered.** A typo becomes a new, silent marker, and the test runs in the wrong tier. Register markers and use `--strict-markers`.

**xfail without strict.** When the bug is fixed the test shows `XPASS` and the run stays green, so nobody notices the stale mark, and the next regression is reported as "expected". Make xfails strict.

**skip where you mean xfail.** A skipped test doesn't run at all, so you never learn when it starts passing. Skip what can't run here; xfail what runs but is known to be wrong.

**A slow tier nobody runs.** If `-m "not slow"` is the only command anyone types, the slow tests rot. Run every tier in CI, as lesson P shows.

## Key points

- Register markers in `pyproject.toml`; `--strict-markers` turns typos into errors.
- `-m`, `-k` and node ids choose what runs; `--lf` and `--ff` speed up fixing.
- `addopts` and `testpaths` keep everyday options in one place.
- skipif for "can't run here", xfail for "known bug"; make xfails strict.
