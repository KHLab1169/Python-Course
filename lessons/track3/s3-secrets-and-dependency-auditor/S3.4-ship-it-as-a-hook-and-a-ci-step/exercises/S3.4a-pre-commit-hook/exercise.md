# Pre-commit hook

Add a .pre-commit-hooks.yaml so others can use the auditor as a pre-commit hook, and a GitHub Actions example.

## Hints

- A tool repository publishes hooks in .pre-commit-hooks.yaml: an id, a name, the entry command, the language (python, so pre-commit installs your package) and whether filenames are passed in.
- With pass_filenames: true, pre-commit runs your command with the staged files as arguments. That is exactly the single-file mode you added to the CLI in S3.3c. Limit it to text files with types: [text].
- Users then reference your repository and a tag in their own .pre-commit-config.yaml. For CI, a GitHub Actions job can install the package and run the full scan with --history --deps; history needs fetch-depth: 0.

## Explanation

The hook reuses the single-file mode of the CLI, so a commit is checked in milliseconds and blocked when the exit code is non-zero. CI runs the slower full scan, including history and dependencies. The classic mistake is forgetting fetch-depth: 0, which gives CI a shallow clone with only the last commit and makes the history scan look clean. Replace YOUR-USER with your GitHub name.

## Checklist

- Add a .pre-commit-hooks.yaml so others can use the auditor as a pre-commit hook, and a GitHub Actions example
