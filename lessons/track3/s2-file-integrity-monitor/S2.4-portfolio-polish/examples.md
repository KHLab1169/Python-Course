# Examples for S2.4

## Worked example: monkeypatch and tmp_path

monkeypatch changes environment variables only for one test and restores them afterwards, so tests never need a real secret. Timings vary between runs.

## Example 1: Filesystem tests with tmp_path and monkeypatch

Every test builds its own small tree in a temporary folder, so they never touch real files or each other. The signing key comes from `monkeypatch`, which removes it after the test. The mode test is skipped automatically on Windows, where Unix permission bits do not exist.

## Example 2: Running it on a schedule, from the README

Meaningful exit codes make the tool composable: cron only sends mail when the scan reports changes. The README covers both scheduled and real-time modes and ends with the honest limitation that matters most for a security tool.
