# Debugging failures and running in CI

Keep a trace and a screenshot of every failing test, open a trace with playwright show-trace, run on other browsers with --browser, and run the whole suite on every push with GitHub Actions.

## Idea

A failing browser test in CI is only useful if you can see what happened. Playwright can record a **trace** for each test: a zip with every action, a DOM snapshot before and after it, network requests, console messages and screenshots, which you replay in the **trace viewer** (`playwright show-trace trace.zip`), stepping through the test like a video you can inspect. pytest-playwright's options `--tracing retain-on-failure`, `--screenshot only-on-failure` and `--video retain-on-failure` keep these artefacts only for failures, in `test-results/`.

Cross-browser coverage is one flag: `--browser chromium --browser firefox --browser webkit` runs every test in each engine (after `playwright install` for each). Flaky tests, ones that pass and fail without code changes, are bugs to fix, usually by replacing sleeps and one-off reads with web-first assertions or by isolating data; `--retries` (via the pytest-rerunfailures plugin) can hide them, so use it sparingly and track what it retries.

In **CI**, the steps are: install dependencies, `playwright install --with-deps chromium` (which also installs the system libraries browsers need), run pytest headless, and **upload `test-results/` as an artefact** when the job fails, so anyone can download the trace and open it locally.

## How

- `pytest --tracing retain-on-failure --screenshot only-on-failure --video retain-on-failure`.
- Put these in `pytest.ini` / `pyproject.toml` as `addopts` so every run uses them.
- `playwright show-trace test-results/<test>/trace.zip` replays a failure.
- `--browser firefox --browser webkit` for cross-browser runs.
- CI: `playwright install --with-deps chromium`; upload `test-results/` on failure.

## Common mistakes

**Recording traces for every passing test.** Slow and huge. Use `retain-on-failure`.

**Re-running flaky tests until green.** The flakiness is a bug. Find the sleep or shared state.

**CI that discards the evidence.** Upload `test-results/` on failure.

## Key points

- Traces record actions, DOM snapshots, network and console; replay with `show-trace`.
- Keep traces, screenshots and videos only on failure.
- `--browser` runs the suite in other engines.
- CI installs browsers with `--with-deps` and uploads results when tests fail.
