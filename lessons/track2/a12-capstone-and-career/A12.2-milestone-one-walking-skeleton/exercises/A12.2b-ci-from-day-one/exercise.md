# CI from day one

Ruff, mypy and pytest pass on every push.

## Hints

- A GitHub Actions workflow lives in .github/workflows/ci.yml: trigger on push and pull_request, check out, set up Python, install with your dev extras, then run each tool as its own step.
- Put tool settings (ruff rules, mypy strict) in pyproject.toml so CI and your laptop run exactly the same checks.
- Run the same command locally before every push. Add the CI badge to your README and protect main so a red build cannot merge.

## Explanation

Separate steps for lint, types and tests make a red build tell you which kind of problem you have. A Python version matrix catches syntax or library differences early, and caching pip keeps runs fast. Running the identical command locally is the habit that keeps CI green; a red main branch that people ignore is worse than no CI at all.

## Checklist

- Ruff, mypy and pytest pass on every push
- You could explain each point out loud to someone else
