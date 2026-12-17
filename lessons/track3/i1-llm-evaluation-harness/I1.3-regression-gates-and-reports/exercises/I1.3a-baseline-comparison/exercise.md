# Baseline comparison

Save run results, compare a new run with the baseline, and exit non-zero when any metric drops below its threshold.

The check is `gate(current_path, baseline_path)`. Both files are JSON like `{"summary": {"facts": 0.9}, "cases": {"ret-01": {"facts": 1.0}}}`. It allows a drop of 0.05, prints each metric that fell further or is missing, and returns the exit code: 1 or 0.

## Hints

- Save each run as JSON with two parts: the summary averages and the per-case scores. The baseline is simply a saved run you have reviewed and committed.
- Compare metric by metric and fail when a score drops by more than an allowed amount. Allow a small tolerance, because model outputs vary a little even at temperature 0.
- Also list individual cases whose score fell sharply, as information. Return exit code 1 from the gate on any regression so CI fails the build.

## Explanation

This builds on I1.2c. A regression gate turns evaluation from a one-off report into a guardrail: a prompt tweak or model upgrade that makes answers worse fails CI just like a broken unit test. The tolerance keeps normal run-to-run noise from causing flaky failures. A common mistake is updating the baseline automatically on every run, which makes the gate useless; update it on purpose, in a reviewed commit.

## Checklist

- Save run results, compare a new run with the baseline, and exit non-zero when any metric drops below its threshold
- The comparison allows a small tolerance, and each drop beyond it is named in the output
- The exit code is 1 on a regression and 0 otherwise, and tests check both
- pytest passes on a fresh clone
- The code is split into functions with clear names, and has no leftover debug prints
