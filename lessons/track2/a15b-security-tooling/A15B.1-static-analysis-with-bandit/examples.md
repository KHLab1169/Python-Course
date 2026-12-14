# Examples for A15B.1

## Worked example: A file with six classic mistakes

Run `bandit -q -f custom --msg-template "{relpath}:{line}: {test_id} [{severity}/{confidence}] {msg}" app.py`. The two LOW findings on the imports are reminders; the `shell=True` call is the only HIGH. Notice what Bandit didn't report: `API_KEY` on line 8 is a real secret, but its name isn't one of the words Bandit looks for. The exit code is 1, so a CI step would fail.

## Example 1: The same functions, fixed

Each function now uses the safe pattern, and `ping` also checks its input, so `subprocess` only ever gets a hostname. The remaining reminders (the import, and running a program found on the PATH) were reviewed and silenced with their ids, each with its reason on the line above. Bandit prints nothing and exits with 0.

## Example 2: A backup tool to clean up

The starting point for exercise A15B.1a. Every function works, and every one has a problem Bandit knows about. Two of them are worse than they look: `extractall` on an untrusted archive can write anywhere ("tar slip", which Bandit reports as B202), and the `assert` that guards deleting disappears when Python runs with `-O`.
