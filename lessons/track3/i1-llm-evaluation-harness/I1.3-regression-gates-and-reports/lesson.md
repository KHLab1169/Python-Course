# Regression gates and reports

Make it useful in CI: compare against a baseline, fail on regressions, keep costs down.

## Idea

An evaluation becomes a **quality gate** when it runs in CI and blocks changes that make things worse. After each run, compare the results with a stored **baseline** (the scores from the last accepted version): overall pass rate, per-tag pass rates, and per-case outcomes. A case that passed before and fails now is a **regression**, and listing those cases by id makes them easy to investigate.

LLM outputs vary between runs even at temperature 0, so gates need tolerance. Allow small drops in aggregate scores (say two percentage points) but treat some cases as **must-pass** (safety refusals, critical facts) with zero tolerance. For noisy metrics, run each case several times or accept a change only when the difference is larger than the run-to-run variation you have measured.

Evaluations cost money and time, so keep them efficient. **Cache** model responses keyed by a hash of everything that affects the output (model, system prompt, messages, temperature): rerunning the suite after changing only the scoring code then costs nothing. Run a small, fast subset on every pull request and the full suite nightly. Track **cost** per run (tokens times price) in the report, so a prompt change that doubles the bill is visible.

## How

- Store a baseline JSON (per-case results and aggregates) after each accepted run.
- Regressions = cases passing in the baseline and failing now; list them by id.
- Gate: fail if the aggregate drops more than a tolerance, or any must-pass case fails.
- Cache key = sha256 of the canonical JSON of model, prompt, messages and settings.
- PR subset vs nightly full run; report tokens and cost.

## Common mistakes

**Gating only on the average.** One fix can hide one regression. List per-case regressions and keep must-pass cases.

**Zero tolerance on noisy metrics.** The gate fails randomly. Measure variance and set tolerances.

**No caching.** Rerunning after a scoring change costs as much as the first run.

## Key points

- Compare each run with a stored baseline; list regressions by case.
- Gate on aggregate tolerance plus strict must-pass cases.
- Cache responses by a canonical hash of everything that affects output.
- Fast PR subset, full nightly runs, and cost in every report.
