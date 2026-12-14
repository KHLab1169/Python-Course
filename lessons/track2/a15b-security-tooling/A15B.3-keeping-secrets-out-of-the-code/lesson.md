# Keeping secrets out of the code

Keep API keys, passwords and signing keys out of the repository: read them from the environment and fail clearly when one is missing, find the ones that slipped in with detect-secrets, block new ones with a baseline and a pre-commit hook, and know what to do when one has already been pushed.

## Idea

A **secret** is anything that grants access: an API key, a database password, the `SECRET_KEY` that signs Flask sessions, a cloud token. Once one is committed, everyone who can read the repository has it, and so does every clone and fork, forever: deleting the line in a later commit leaves it in the history. Public repositories are scanned by bots within minutes of a push.

**Secrets come from the environment.** The code reads `os.environ["APP_API_KEY"]`; each place the app runs (your computer, CI, production) sets its own values. On your computer a `.env` file that is listed in `.gitignore` holds them, and a committed `.env.example` lists the names with dummy values so people know what to set. Load settings in one place at start-up, check them all, and fail with a message that names every missing setting (never its value), instead of failing deep inside a request later.

**detect-secrets finds what slipped in.** Bandit only spots suspicious variable names. A secret scanner looks at the values: high-entropy strings, and known formats such as AWS keys, private key headers, GitHub and Stripe tokens. `detect-secrets scan` reports each finding with its file, line and kind, storing a hash of the secret rather than the secret itself.

**A baseline makes it usable on an old project.** `detect-secrets scan > .secrets.baseline` records what's there today; you review those (`detect-secrets audit .secrets.baseline` marks each as real or a false positive) and commit the file. From then on, `detect-secrets-hook --baseline .secrets.baseline <files>`, run by a pre-commit hook and in CI, fails only on secrets that aren't in the baseline: new ones. A test fixture that only looks like a secret can carry `# pragma: allowlist secret`.

**When a secret has leaked, rotate it first.** Revoke the key at its provider and make a new one, then update every place that uses it. Only after that, if you want, rewrite the history (`git filter-repo`) to remove the old value. Rewriting alone doesn't help: someone may already have a copy. GitHub's push protection and secret scanning catch many known formats too, but they're a second line, not the plan.

## How

- `os.environ["NAME"]` for required settings, `os.environ.get("NAME", default)` for optional ones; check them all at start-up.
- `.env` in `.gitignore`; a committed `.env.example` with the names and dummy values.
- `pip install detect-secrets`; `detect-secrets scan` (whole repository) or `detect-secrets scan path`.
- `detect-secrets scan > .secrets.baseline`, `detect-secrets audit .secrets.baseline`, commit the baseline.
- `detect-secrets-hook --baseline .secrets.baseline $(git ls-files)` fails on new secrets.
- `# pragma: allowlist secret` on a fake secret in a test.
- Leaked: revoke and replace the secret first, then clean the history if you want.

## Common mistakes

**Deleting the secret in a new commit and calling it fixed.** It's still in the history and in every clone. Rotate it.

**Printing settings at start-up for debugging.** The secret ends up in logs that many more people can read. Print names, never values; give settings objects a `__repr__` that hides secrets.

**A default value for a secret.** `os.environ.get("SECRET_KEY", "dev")` means production quietly runs with "dev" when someone forgets to set it. Required secrets have no default.

**Committing `.env` "just once" to share it with a colleague.** Share secrets through a password manager or your platform's secret store, never through git.

## Key points

- Secrets come from the environment; one settings loader checks them all and names what's missing.
- `.env` is ignored by git; `.env.example` is committed.
- detect-secrets finds secrets by their values; a reviewed baseline plus a hook blocks new ones.
- A leaked secret is rotated first; removing it from history comes second.
