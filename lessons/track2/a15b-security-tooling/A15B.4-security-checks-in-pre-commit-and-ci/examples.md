# Examples for A15B.4

## Worked example: Thresholds, Bandit and Ruff on the same file

Lesson A15B.1's original `app.py`, scanned the way a CI gate would. With `-ll -ii`, Bandit leaves out the LOW import reminders and the LOW hard-coded password, and reports the four findings that would fail the build. Ruff's `S` rules find the same problems with their own codes (S608 is B608, and so on), including the password, because Ruff has no severity threshold: you choose rules by code instead.

## Example 1: A pre-commit run

The configuration in Example 1 runs Ruff with the `S` rules, Bandit and detect-secrets on lesson A15B.1's fixed `app.py`. Bandit and detect-secrets pass, but Ruff fails: the `subprocess.run` line carries `# nosec B603 B607`, which Ruff doesn't read. Adding `# noqa: S603, S607` to the same line (or dropping one of the two tools) makes the run pass. This was the second run; the first also prints a line for each hook environment it installs.
