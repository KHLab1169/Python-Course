# Configuration from the environment

Complete load_config(env), which turns a mapping of environment variables (such as os.environ) into the frozen Config dataclass given in the starter.

Rules, checked in this order:
- DATABASE_URL is required; surrounding spaces are stripped. Missing or blank: "DATABASE_URL is required".
- PORT (default 8000) must be a whole number from 1 to 65535.
- WORKERS (default 2) must be a whole number from 1 to 64.
- For both: not a number gives "PORT must be a whole number, got 'http'"; out of range gives "PORT must be between 1 and 65535, got 70000".
- DEBUG (default False) accepts 1, true, yes, on and 0, false, no, off in any letter case. Anything else: "DEBUG must be true or false, got 'maybe'".
- Other variables are ignored.

Collect every problem and raise ConfigError(problems) once, so an operator can fix them all in one go. With no problems, return the Config.

Example: load_config({"DATABASE_URL": "postgres://db/app", "PORT": "9090"}) gives Config("postgres://db/app", 9090, False, 2).

## Hints

- Keep a list of problems and a dictionary of values, and only raise at the end.
- PORT and WORKERS follow the same rule with different limits, so loop over (name, low, high) tuples; int() raises ValueError for text that is not a number.
- For DEBUG, lower-case the stripped text and test membership in two sets of accepted words.

## Explanation

Validating all settings at start-up and reporting every problem together respects the operator's time: one failed deploy shows the whole list. A frozen dataclass gives the rest of the program typed, read-only settings instead of string lookups scattered through the code. Libraries such as pydantic-settings do the same job with less code, and the rules here (required, ranges, booleans from words) are the ones they implement.
