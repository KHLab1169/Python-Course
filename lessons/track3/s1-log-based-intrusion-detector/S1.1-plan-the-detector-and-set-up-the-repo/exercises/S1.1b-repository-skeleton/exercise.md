# Repository skeleton

Create the repo with src/intrusion_watch, tests, a sample_logs folder with an SSH auth log and an nginx access log, a pyproject.toml with a console command, and one passing test.

## Hints

- Use the src layout: src/intrusion_watch/ for the package, tests/ beside it, and sample_logs/ for fixtures.
- In pyproject.toml, [project.scripts] maps the command name to a function, and [tool.pytest.ini_options] pythonpath = ["src"] lets pytest import the package without installing it.
- Make the sample logs tell a story you can assert on later: one address with many failures, one with many 404s, normal traffic, and one junk line.

## Explanation

The src layout stops tests from accidentally importing files from the project root, so they test what users install. The ruff and mypy settings live in pyproject.toml so CI and your editor agree. The sample logs are designed now so later tests can make exact assertions (6 failures, 12 404s, 1 junk line). Forgetting the trailing junk line is a common slip: you want to prove bad input is counted, not fatal.

## Checklist

- Create the repo with src/intrusion_watch, tests, a sample_logs folder with an SSH auth log and an nginx access log, a pyproject.toml with a console command, and one passing test
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
- pytest passes on a fresh clone
