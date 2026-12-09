# Tests and CI

Test baseline, compare and signature checks using tmp_path, and run them in GitHub Actions.

## Hints

- Give the CLI three subcommands (init, check, watch) and distinct exit codes: 0 clean, 1 changes, 2 errors.
- In tests, copy the sample files into tmp_path and set the key with monkeypatch.setenv in a fixture.
- Test the unhappy paths too: an edited baseline and a missing key must both return 2 with a clear message.

## Explanation

Catching the known error types in one place in main() turns stack traces into one-line messages and a consistent exit code, which is what scripts and CI need. The tampered-baseline test is the one to show in an interview: it proves the security property end to end. Running CI on Linux and macOS catches path and permission differences early.

## Checklist

- Test baseline, compare and signature checks using tmp_path, and run them in GitHub Actions
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
- pytest passes on a fresh clone
