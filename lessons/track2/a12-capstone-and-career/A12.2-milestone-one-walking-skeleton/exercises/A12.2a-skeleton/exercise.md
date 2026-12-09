# Skeleton

The smallest slice that works from input to output, with a test.

## Hints

- Choose one resource and two operations that go all the way through: an HTTP request, a database write, a database read, a response.
- Use the real layout from day one: pyproject.toml, src/<package>/, tests/. One test that calls the API through TestClient is enough.
- Deploy it now with the Dockerfile from 10.5b, even though it does almost nothing. Finding hosting problems in week one is the point.

## Explanation

A walking skeleton proves the architecture works end to end before you invest in features: packaging, the database connection, the web layer, tests and deployment all exist, even if each is minimal. The src/ layout stops tests from accidentally importing code that is not installed. The round-trip test (write, then read back) is worth more than ten unit tests at this stage because it touches every layer.

## Checklist

- The smallest slice that works from input to output, with a test
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
