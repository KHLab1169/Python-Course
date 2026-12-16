# Load settings safely

Write settings.py with a load_settings(env) function that builds a Settings object from a mapping such as os.environ. SECRET_KEY and DATABASE_URL are required; SECRET_KEY must be at least 32 characters. DEBUG is optional and false by default, and accepts only true, false, 1 or 0 (in any capitals). PORT is optional, 8000 by default, and must be a whole number from 1 to 65535.

If anything is wrong, raise one SettingsError whose message lists every problem at once, naming each setting but never including a value. Printing a Settings object (its repr) must not show the secret key or the password inside DATABASE_URL.

Write test_settings.py for each rule, and the .env.example and .gitignore lines the project needs.

`Settings` has the fields secret_key, database_url, debug and port. Put the .env.example and .gitignore lines in comments at the end.

## Hints

- Collect problems in a list and raise once at the end, so someone deploying sees everything that's missing in one go.
- A dataclass field with repr=False is left out of the repr; for DATABASE_URL, show it with the password replaced by ***.
- urllib.parse.urlsplit(url).password gives the password inside a URL, if there is one.
- In the tests, pass a plain dict as env, so nothing depends on your real environment.

## Explanation

Loading everything in one place at start-up turns a missing setting into a clear error before the app serves anything, with every problem listed at once. Leaving values out of errors and the repr matters because both end up in logs and bug reports, which far more people can read than the production environment. The tests pass dictionaries, so they're fast, never touch the real environment, and can try every bad value.

## Checklist

- load_settings(env) checks required and optional settings and raises one error listing every problem
- Error messages and the repr never show a secret
- test_settings.py covers each rule with plain dictionaries
- .env.example and the .gitignore line
