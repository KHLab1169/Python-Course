# Examples for A8B.P

## Worked example: The suite you inherit

Every test passed, which is why nobody changed it. Read it for problems before you start the exercises: a calendar shared by every test, setup copied into each one, the real date, a file written to the current folder, and a notifier that sleeps a fifth of a second for every booking. The project fixes all of them.

## Example 1: A layout for the rescued suite

Unit tests and integration tests live in separate folders, each with the fixtures it needs. The root `conftest.py` holds what both share, and `pyproject.toml` registers the markers and points pytest at the package.
