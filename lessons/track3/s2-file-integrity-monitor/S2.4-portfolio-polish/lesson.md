# Portfolio polish

Tests, CI, README and CV bullets.

## Idea

Polish the monitor the same way as the first project, with a few specifics. Its tests touch the file system, so they rely on **`tmp_path`**: each test builds a small tree of files, takes a baseline, changes something and asserts the exact report. Cover each change type (content, mode, added, deleted), the exclusions, unreadable files, and the baseline signature. Tests that depend on secrets or environment use **`monkeypatch`** to set variables (the HMAC key, the config path) without touching the real environment.

Permission and owner behaviour differs between operating systems (Windows has no Unix modes), so mark such tests with `skipif(sys.platform == "win32")` and run CI on Linux and macOS, or on Windows too with those skips. A test that runs the command-line entry point end to end (`main(["scan", ...])` returning an exit code, 0 for no changes and 1 for changes, so it can be used in scripts) proves the pieces work together.

The README explains the threat model honestly, shows a real report, and documents how to run it on a schedule (a cron line or systemd timer) and in real-time mode. CV bullets again name techniques and results: chunked SHA-256 hashing, HMAC-signed baselines, debounced real-time events, cross-platform tests.

## How

- `tmp_path` trees per test; one test per change type and edge case.
- `monkeypatch.setenv("FIM_KEY", ...)` for secrets; never real keys in tests.
- `pytest.mark.skipif(sys.platform == "win32", reason="no Unix modes")` where needed.
- Exit codes: 0 unchanged, 1 changes found, 2 errors; test `main(argv)` end to end.
- README: threat model, real report, cron/systemd example, CV bullets.

## Common mistakes

**Tests that write to real system paths.** Use `tmp_path`.

**Real secrets in tests.** Use `monkeypatch` with test-only values.

**Assuming Unix permissions everywhere.** Skip those tests on Windows, explicitly.

## Key points

- Filesystem tests with `tmp_path`; secrets via `monkeypatch`.
- Skip platform-specific tests explicitly; run CI on several systems.
- Meaningful exit codes make the tool scriptable.
- README with threat model, real report and scheduling examples.
