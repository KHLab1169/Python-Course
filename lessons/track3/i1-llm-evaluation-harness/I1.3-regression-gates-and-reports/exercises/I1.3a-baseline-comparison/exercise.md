# Baseline comparison

Save run results, compare a new run with the baseline, and exit non-zero when any metric drops below its threshold.

## Hints

- Save each run as JSON with two parts: the summary averages and the per-case scores. The baseline is simply a saved run you have reviewed and committed.
- Compare metric by metric and fail when a score drops by more than an allowed amount. Allow a small tolerance, because model outputs vary a little even at temperature 0.
- Also list individual cases whose score fell sharply, as information. Return exit code 1 from the gate on any regression so CI fails the build.

## Explanation

This builds on I1.2c. A regression gate turns evaluation from a one-off report into a guardrail: a prompt tweak or model upgrade that makes answers worse fails CI just like a broken unit test. The tolerance keeps normal run-to-run noise from causing flaky failures. A common mistake is updating the baseline automatically on every run, which makes the gate useless; update it on purpose, in a reviewed commit.

## Checklist

- Save run results, compare a new run with the baseline, and exit non-zero when any metric drops below its threshold
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
- pytest passes on a fresh clone
