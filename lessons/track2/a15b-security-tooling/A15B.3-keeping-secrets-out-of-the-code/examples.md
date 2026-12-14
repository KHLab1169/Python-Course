# Examples for A15B.3

## Worked example: Scanning a project for secrets

The script writes a small project into a temporary folder and runs `detect-secrets scan` on it, then prints one line per finding. The API key is found twice: once because it looks random (high entropy) and once because of its name. The private key is found by its format, and `DATABASE_URL` because a URL with a password in it is a known pattern. The test fixture's fake token is skipped because of its allowlist comment. The placeholder URL in `.env.example` is reported too: a false positive, because `user:password` looks exactly like credentials. That's what the review step is for: `detect-secrets audit` marks it as not a secret in the baseline, and it never fails a commit again.

## Example 1: A baseline, then a new secret

The current findings are recorded in a baseline, so the hook passes: those are known and (after review) accepted. Then someone adds a GitHub token to a new file. The hook reports only the new one, and exits with 1, which stops the commit.
