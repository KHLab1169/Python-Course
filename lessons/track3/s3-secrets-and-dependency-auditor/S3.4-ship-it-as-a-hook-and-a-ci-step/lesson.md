# Ship it as a hook and a CI step

Make it easy for others to adopt.

## Idea

A security tool only helps if people run it, so the last step is making adoption effortless. The two standard integration points are a **pre-commit hook**, which runs on the developer's machine before each commit and stops a secret before it ever enters history, and a **CI step**, which runs on every push and pull request as a safety net for anyone who skipped the hook.

For pre-commit, publish a `.pre-commit-hooks.yaml` in your repository describing the hook (id, entry command, which files it receives); users then add your repository and hook id to their own `.pre-commit-config.yaml`. In pre-commit mode the tool should scan only the **staged files** it is given, and be fast, or people will bypass it with `--no-verify`.

**Exit codes** carry the result to both: 0 means clean, and non-zero means findings, ideally with distinct bits (1 for secrets, 2 for vulnerable dependencies, 3 for both) so pipelines can treat them differently. Offer **machine-readable output** too: JSON for scripts, and **SARIF**, the standard format that GitHub code scanning displays as annotations on the pull request's diff. Package it so `pipx install` or `uvx` runs it in one command, and document all three ways to use it in the README.

## How

- `.pre-commit-hooks.yaml`: `id`, `name`, `entry`, `language: python`, `types: [text]`.
- Pre-commit mode: scan only the file paths passed as arguments; keep it under a second.
- Exit code bit flags: 1 secrets, 2 dependencies; 0 clean; distinct code for tool errors.
- `--format text|json|sarif`; upload SARIF with `github/codeql-action/upload-sarif`.
- Publish to PyPI; document pre-commit, CI and one-off use.

## Common mistakes

**A slow pre-commit hook.** Developers bypass it. Scan only staged files.

**One exit code for everything.** Pipelines cannot tell secrets from outdated packages. Use distinct bits.

**Text-only output.** Tools and dashboards cannot consume it. Offer JSON and SARIF.

## Key points

- Pre-commit stops secrets before they enter history; CI is the safety net.
- Scan only staged files in hooks, and keep them fast.
- Exit code bits and JSON/SARIF output make results machine-readable.
- Publish so it runs with one command; document every way to adopt it.
