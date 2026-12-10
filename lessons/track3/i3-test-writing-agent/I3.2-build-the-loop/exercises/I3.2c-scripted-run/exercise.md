# Scripted run

Use a scripted fake model to drive the loop to the coverage target on a sample module, as a repeatable test.

## Hints

- Write a pytest test that builds the sample project in tmp_path and wires the real toolbox, so the loop, the runner and the coverage feedback are all exercised for real.
- Script the model the way a good run would go: read the module, write the partial tests and run them, ask for coverage, write the full tests and run again.
- Assert the stop reason, the final coverage and the number of steps, and add a second test where the scripted tests fail, to prove the agent does not report success on red tests.

## Explanation

Scripting the model removes the only non-deterministic part, so this test checks the real loop, real file writes, real pytest and real coverage parsing on every CI run, for free. The failing-tests case guards the most important rule: an agent must never report success on red tests, even with a target of zero. A common mistake is testing the agent only with mocked tools, which misses bugs in how tool results are parsed and fed back.

## Checklist

- Use a scripted fake model to drive the loop to the coverage target on a sample module, as a repeatable test
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
- pytest passes on a fresh clone
