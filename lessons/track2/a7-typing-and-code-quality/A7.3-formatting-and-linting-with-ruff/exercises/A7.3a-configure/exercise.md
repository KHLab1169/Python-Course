# Configure

Add Ruff config, fix every finding and note three rules you disagree with.

## Hints

- Put the configuration under [tool.ruff] and [tool.ruff.lint] in pyproject.toml.
- Run ruff check --fix first, then ruff format, then look at what is left and fix it by hand.
- Use ruff rule <CODE> to read why a rule exists before you add it to ignore.

## Explanation

Selecting rule families explicitly makes the project's standard visible in the repo. Each ignore carries a comment saying why, so the next person does not have to guess. Some findings, such as the N802 function name here, need a human fix because renaming changes behaviour for callers.

## Checklist

- Add Ruff config, fix every finding and note three rules you disagree with
