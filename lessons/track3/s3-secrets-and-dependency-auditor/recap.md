# Recap: Secrets and dependency auditor

## Summary

- Credential formats can be matched precisely with anchored regular expressions, and an entropy check tuned on sample data catches generic tokens.
- git ls-files and git log -p let you scan exactly what a repository tracks, including secrets that were deleted in later commits.
- A hash-based baseline lets a team adopt a scanner on an old codebase while still failing on anything new.
- The OSV batch API checks every pinned dependency in one request; caching keeps repeated runs fast.
- Bit-flag exit codes, a pre-commit hook and a CI job turn a script into a tool other teams can adopt.

## Functions

| Call | What it does |
| --- | --- |
| re.compile, \b, groups | Precise credential patterns that report only the secret value |
| math.log2, collections.Counter | Shannon entropy for the high-entropy rule |
| git ls-files --exclude-standard | List the files git tracks, respecting .gitignore |
| git log -p --unified=0 | Read every added line in history with its commit |
| hashlib.sha256 | Fingerprints for the baseline file |
| tomllib | Read pyproject.toml dependencies |
| urllib.request | Call the OSV querybatch and vulns endpoints |
| http.server | A local fake OSV server so tests run offline |
| argparse | The repo-auditor command line |
| .pre-commit-hooks.yaml | Publish the scanner as a pre-commit hook |

## Next

The next project, the LLM evaluation harness, applies the same QA discipline to AI systems: golden data, scores and a CI gate.

## Explore further

- Add rules for more providers and load them from a TOML file so users can add their own.
- Verify findings by checking whether a token is still active, only for providers that offer a safe verification endpoint.
- Output SARIF so findings appear in GitHub's code scanning tab.
- Support lock files (uv.lock, poetry.lock) so transitive dependencies are checked too.

## Repository

repo-auditor

## For your CV

- Built repo-auditor, a Python CLI and pre-commit hook that detects leaked credentials in code and git history and flags vulnerable dependencies through the OSV API; scanned [N] repositories and found [N] issues.
- Designed it for team adoption: masked output, hash-based baseline for legacy findings, CI-friendly exit codes and an offline test suite with [N]% coverage in GitHub Actions.
