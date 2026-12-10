# --- README.md ---
# repo-auditor

Find leaked credentials and vulnerable dependencies before they reach your main branch.

```text
$ repo-auditor . --history --deps
SECRET  app/settings.py:12: github-token ghp_********************************
SECRET  3f2a9c1e0b config.py:4: aws-access-key-id AKIA****************
VULN    flask==2.0.1 GHSA-xxxx-xxxx-xxxx: ... (upgrade to 2.2.5)
NOTE    requests is not pinned, so it was not checked
exit code 3
```

## Features
- Six credential formats plus a tuned high-entropy check, with masked output
- Scans the working tree (respecting .gitignore) and every commit in history
- Checks pinned dependencies against the OSV database, with caching
- Baseline file to accept known findings without storing secrets
- Works as a CLI, a pre-commit hook and a CI step; exit codes 0, 1, 2, 3

## Install and use
```bash
pip install git+https://github.com/YOUR-USER/repo-auditor
repo-auditor .                       # working tree
repo-auditor . --history --deps      # everything
```
Pre-commit: see `.pre-commit-hooks.yaml`. CI: see `example/.github/workflows/audit.yml`.

## How it works
```mermaid
flowchart LR
  A[git ls-files] --> B[scan_line rules]
  C[git log -p] --> B
  B --> D[baseline filter] --> E[report and exit code]
  F[requirements / pyproject] --> G[OSV querybatch] --> E
```

## Limitations
- Regex and entropy rules miss secrets in unusual formats and can flag random test data.
- Only exact pins (==) are checked against OSV.
- A secret found in history must be rotated: rewriting history does not undo a leak.

## Development
`pip install -e . pytest` then `pytest`. Tests run offline against a local fake OSV server.

# --- CV bullets ---
- Built repo-auditor, a Python CLI and pre-commit hook that detects leaked credentials in code and git history (regex plus entropy rules) and flags vulnerable dependencies through the OSV API; scanned [N] repositories and found [N] issues.
- Designed the tool for adoption: masked output, a hash-based baseline for legacy findings, bit-flag exit codes for CI, and an offline test suite with [N]% coverage running in GitHub Actions.