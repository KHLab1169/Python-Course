# Hooked up

pre-commit runs both automatically.

## Hints

- Combine the ruff and mypy hooks from 7.3b in one .pre-commit-config.yaml.
- The mypy hook runs in its own environment, so list any third-party packages it needs under additional_dependencies.
- pre-commit run --all-files should pass before you rely on the hook for new commits.

## Explanation

Hooks from three repositories run in order on each commit: housekeeping first, then lint and format, then type checks. pre-commit caches each hook's environment, so only the first run is slow. Keep the mypy hook's arguments the same as CI so a commit that passes locally also passes there.

## Checklist

- pre-commit runs both automatically
