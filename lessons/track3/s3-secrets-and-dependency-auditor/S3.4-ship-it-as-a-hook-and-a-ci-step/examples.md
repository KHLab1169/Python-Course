# Examples for S3.4

## Worked example: Exit codes as bit flags

Any non-zero code fails a CI step or a pre-commit hook, and the bits still tell a wrapper script which check failed. This is the same convention tools like grep and many linters use.

## Example 1: Exit codes as bit flags, and JSON output for machines

Each kind of problem sets its own bit, so one number tells a pipeline everything: 3 means both, and a script can block merges on secrets while only warning on dependencies by testing the bits. The JSON form carries the same information for other tools.

## Example 2: Adopting the auditor in three ways

The pre-commit hook stops secrets on the developer's machine, before they reach history; CI catches whatever slips through and uploads SARIF so findings appear as annotations on the pull request; and the one-off command lets anyone try it without installing anything permanently.
