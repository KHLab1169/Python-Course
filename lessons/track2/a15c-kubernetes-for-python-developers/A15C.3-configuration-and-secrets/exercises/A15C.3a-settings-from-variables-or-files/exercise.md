# Settings from variables or files

Write config.py with load_config(env) for the reading list app (A10A.P) on Kubernetes. SECRET_KEY is required and may come from SECRET_KEY or from the file named in SECRET_KEY_FILE; setting both is an error, because nobody could tell which one is used. DATABASE_URL works the same way but is optional, defaulting to sqlite:///shelf.db. LOG_LEVEL is optional (debug, info, warning or error; info by default) and only comes from the environment. A file that doesn't exist or is empty, or a variable set to an empty value (SECRET_KEY=""), is an error naming the variable, never showing a value. Strip one trailing newline from file contents, and nothing else.

Return a dictionary ready for app.config. Write test_config.py with tmp_path files and plain dictionaries, and the Secret command and Deployment lines that provide SECRET_KEY as a file.

The dictionary has the keys SECRET_KEY, SQLALCHEMY_DATABASE_URI and LOG_LEVEL. Put the Secret command and the Deployment lines in comments at the end.

## Hints

- One helper, from_env_or_file(env, name), returns the value or None, and raises for both-set, an empty value, a missing file or an empty file.
- Use removesuffix("\n"), not strip(): a secret may legitimately end with spaces.
- Collect problems and raise one ConfigError listing them all, as in A15B.3.
- In tests, write the file with tmp_path / "secret" and pass its path in the env dictionary.

## Explanation

Supporting both forms lets the same image run with a plain variable on your computer and a mounted file on the cluster, and refusing both at once prevents a confusing situation where a stale variable silently wins. Stripping exactly one newline handles how files are usually written without changing the secret itself. Errors name the setting and never show values, so they're safe to log.

## Checklist

- SECRET_KEY and DATABASE_URL from a variable or a _FILE; both set is an error
- Missing and empty files, and an empty variable, are errors that name it
- Exactly one trailing newline is stripped
- test_config.py, and the Secret and Deployment lines
