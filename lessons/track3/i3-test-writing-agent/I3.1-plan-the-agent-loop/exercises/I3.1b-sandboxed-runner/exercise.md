# Sandboxed runner

Run pytest with coverage in a temporary copy of the project with a timeout, and return structured results.

## Hints

- Copy the project into a temporary directory with shutil.copytree and run pytest there, so generated tests can never change the real files.
- Run python -m pytest with --cov=MODULE --cov-branch --cov-report=json:cov.json and a timeout. Give the process a minimal environment so secrets such as API keys are not passed to generated code.
- Parse the counts from pytest's summary line with a regular expression, read totals.percent_covered from the JSON report, and return everything in a dataclass with a to_dict method for the tool result.

## Explanation

Working in a copy means a generated test that deletes files or edits the module only damages a temporary folder, and the timeout turns an infinite loop into a normal result. Passing only PATH and PYTHONPATH keeps your API key away from generated code. This is damage limitation, not a security sandbox: generated code can still reach the network and your user's files, so run the agent in a container when you point it at code you do not trust. A common mistake is parsing pytest's colourful output with fixed positions instead of a regex on the summary line.

## Checklist

- Run pytest with coverage in a temporary copy of the project with a timeout, and return structured results
- Tests run in a temporary copy, so a generated test can't change the real files
- A test that loops forever is stopped by the timeout and reported
- pytest passes on a fresh clone
- The code is split into functions with clear names, and has no leftover debug prints
