# Lint clean

ruff check and ruff format --check both pass.

## Hints

- Add the [tool.ruff] settings from 7.3 to the project's pyproject.toml.
- Let ruff check --fix and ruff format handle the mechanical changes.
- Re-run both in check-only mode: ruff check . and ruff format --check . must exit with status 0.

## Explanation

The check-only commands are what CI and pre-commit run, so they are the real definition of lint clean. Running the fixer first keeps the manual work to the few findings that need judgment. If ruff format and a lint rule disagree, the formatter wins; that is why E501 is often ignored.

## Checklist

- ruff check and ruff format --check both pass
