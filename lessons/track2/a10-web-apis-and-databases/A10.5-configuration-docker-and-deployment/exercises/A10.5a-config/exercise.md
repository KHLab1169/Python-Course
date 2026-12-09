# Config

Read settings with pydantic-settings and keep secrets out of the repo.

## Hints

- Subclass BaseSettings with an env_prefix and env_file='.env'. Give safe defaults to harmless settings and no default to secrets, so a missing secret is an error at startup.
- Type secrets as SecretStr: printing or logging the settings shows asterisks, and you call get_secret_value() only where the secret is used.
- Wrap construction in an @lru_cache get_settings() function and use it as a FastAPI dependency. Commit a .env.example with placeholder values and put .env in .gitignore.

## Explanation

Making secret_key required means a misconfigured server fails at startup with a clear message instead of running with a guessable key. SecretStr keeps the value out of logs and tracebacks. lru_cache builds the settings once, and because it is a dependency, tests can override it. The most common mistake is committing .env; commit .env.example instead so others know which variables exist.

## Checklist

- Read settings with pydantic-settings and keep secrets out of the repo
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
