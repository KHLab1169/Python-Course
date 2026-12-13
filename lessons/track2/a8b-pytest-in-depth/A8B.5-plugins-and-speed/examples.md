# Examples for A8B.5

## Worked example: A test that only passes when another one ran first

Run one after the other, `test_remember` set a module-level variable that `test_recall` then read, so both passed. With `-n 2` each test ran in its own worker process, which had never run `test_remember`, and `test_recall` failed. Parallel runs find hidden dependencies like this one; the fix is to give the test what it needs through a fixture.

## Example 1: A --runslow option in conftest.py

The two hook functions in conftest.py are a plugin. A plain run skipped the test marked slow, with the reason in the summary; `--runslow` ran it. The marker is registered in the same hook file with `config.addinivalue_line`, so `--strict-markers` accepts it.
