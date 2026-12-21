# Run it for real and report

Move the suite into a small project on your computer and run it with real Hypothesis and pytest.

- A package with merge_intervals in src/intervals/merge.py, and your Hypothesis suite in tests/test_merge.py.
- Put each of the five bugs into merge_intervals in turn, run pytest, and record the falsifying example Hypothesis reports after shrinking.
- Pin the two most interesting ones as @example cases, so they run every time.
- A CI workflow (GitHub Actions or similar) that runs pytest on every push, with HYPOTHESIS_PROFILE or settings tuned so CI runs more examples than your quick local runs.
- A short BUGS.md: for each planted bug, the shrunk example and one sentence on which property caught it.

## Hints

- settings.register_profile("ci", max_examples=1000) and settings.load_profile(os.getenv("HYPOTHESIS_PROFILE", "default")) in tests/conftest.py give you a heavier CI run.
- Commit the .hypothesis folder to .gitignore: the example database is a local cache, not source.
- Run pytest with -p no:randomly or a fixed seed if you also use pytest-randomly, so reports are easy to compare.

## Explanation

Shrunk examples are the payoff of real Hypothesis: the planted bugs come back as two or three tiny intervals that make the cause obvious, which is exactly what goes in a bug report. Profiles let the same suite be quick on your machine and thorough in CI, and pinning examples turns today's findings into permanent regression tests.

## Checklist

- The suite passes with real Hypothesis and pytest against the correct merge_intervals
- Each of the five bugs makes at least one test fail, with its shrunk example recorded in BUGS.md
- Two of the examples are pinned with @example
- CI runs the suite on every push, with more examples than the local default
- .hypothesis is in .gitignore
