# Environment config

Load settings from environment variables with defaults and clear errors when a required one is missing.

## Hints

- Read from a mapping parameter that defaults to os.environ, so tests can pass a plain dict.
- Go through every required name and collect the missing ones in a list before raising, so the user sees all problems at once.
- Convert types explicitly: int() for numbers and a set of truthy words such as {'1', 'true', 'yes', 'on'} for booleans.

## Explanation

Failing at start-up with every missing name listed is far kinder than crashing halfway through a request. Environment variables are always strings, so 'false' is truthy in Python unless you parse it, which is the classic bug this guards against. Never print secrets in logs or errors; the demo masks the key for that reason.
