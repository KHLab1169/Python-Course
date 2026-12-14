# A security workflow

Write .github/workflows/security.yml for a Python project with its code in src/, a requirements.txt, a .secrets.baseline, and the audit_gate.py and ignores.json from exercise A15B.2a. It runs on pushes and pull requests to main and every Monday morning. The workflow's token can only read the repository unless a job needs more.

Three jobs: one runs Bandit on src/ failing on medium-or-higher severity and confidence; one runs detect-secrets-hook with the baseline over every tracked file; one runs pip-audit on requirements.txt with JSON output and then audit_gate.py, so recorded exceptions are respected. A fourth job runs CodeQL for Python. Pin each action to a version.

## Hints

- on: push: branches: [main], pull_request: branches: [main], schedule: - cron: "0 6 * * 1".
- permissions: contents: read at the top; the CodeQL job adds security-events: write.
- pip-audit exits with 1 when it finds anything; use || true on it, so audit_gate.py makes the decision.
- git ls-files lists every tracked file; xargs passes them to the hook.

## Explanation

Splitting the checks into jobs makes each failure obvious in the pull request and lets them run in parallel. The schedule matters most for the audit, because new advisories arrive without any change to the code. Letting audit_gate.py decide, instead of pip-audit's own exit code, means a recorded and still-valid exception doesn't fail the build, while an expired one does. The token is read-only except where CodeQL must upload results.

## Checklist

- Runs on push, pull request and a weekly schedule
- Read-only token by default; CodeQL alone gets security-events: write
- Bandit with -ll -ii, detect-secrets with the baseline, pip-audit through audit_gate.py, and CodeQL
- Every action pinned to a version
