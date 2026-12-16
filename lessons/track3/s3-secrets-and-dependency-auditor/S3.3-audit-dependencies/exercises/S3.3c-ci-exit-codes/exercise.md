# CI exit codes

Exit with different codes for secrets found, vulnerable dependencies found, and clean, so CI can fail the build.

Work the code out in `exit_code(findings, vulnerabilities)`, from the two lists of what was found: 0 for clean, 1 for secrets, 2 for vulnerable dependencies and 3 for both. Your main() returns its result.

## Hints

- Use exit codes as bit flags: 1 for secrets, 2 for vulnerable dependencies, so 3 means both. CI can then fail on either, and a script can still tell which one happened.
- Accept a list of paths: a folder runs the tree scan (and history when asked), a single file runs scan_file. That second mode is what a pre-commit hook needs later.
- Have main() return the code instead of calling sys.exit, so tests can call it directly. Console scripts pass the return value of main() to sys.exit for you.

## Explanation

This ties together every earlier piece (S3.2a to S3.3b). Bit-flag exit codes keep the CLI simple for CI while preserving which check failed. Returning the code from main() keeps the function testable; calling sys.exit inside it is the common mistake that makes tests awkward. Run it in a real repository with repo-auditor . --history --deps.

## Checklist

- Exit with different codes for secrets found, vulnerable dependencies found, and clean, so CI can fail the build
- The exit code is 1 for secrets, 2 for dependencies, 3 for both and 0 for clean, each tested
- The README shows the CI step that fails the build
- pytest passes on a fresh clone
- The code is split into functions with clear names, and has no leftover debug prints
