# Gate

Add a CI badge and a coverage threshold that fails the build.

## Hints

- pytest-cov can fail the run below a threshold. Put the setting in pyproject.toml so local runs and CI use the same rule.
- Under [tool.coverage.report] set fail_under = 90. Then prove the gate works by making it fail once on purpose.
- The badge URL is https://github.com/OWNER/REPO/actions/workflows/ci.yml/badge.svg. To block merges, add branch protection on main that requires the CI checks.

## Explanation

A threshold in pyproject.toml keeps coverage from sliding as the code grows: any change that adds untested code fails the build. Seeing the gate fail once is the only way to know it is wired up; a typo in the config is silently ignored. Branch protection makes the check binding, since a red badge alone does not stop a merge.

## Checklist

- Add a CI badge and a coverage threshold that fails the build
- You could explain each point out loud to someone else
