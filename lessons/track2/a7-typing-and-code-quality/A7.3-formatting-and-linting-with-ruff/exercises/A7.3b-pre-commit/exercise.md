# Pre-commit

Install hooks for ruff and mypy and watch one block a bad commit.

## Hints

- pre-commit reads .pre-commit-config.yaml at the repo root; each entry names a hook repository and a rev.
- Run pre-commit install once so git calls the hooks on every commit.
- Commit a file with an unused import and no annotations. The commit should fail before it is created.

## Explanation

Hooks run on the staged files before git creates the commit, so a failing check means nothing was committed. ruff --fix may rewrite the file; you then review the change, stage it and commit again. Pin rev to a tag and update with pre-commit autoupdate rather than tracking a moving branch.

## Checklist

- Install hooks for ruff and mypy and watch one block a bad commit
