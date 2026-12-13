# Why reruns would hide them

Your team lead suggests installing pytest-rerunfailures with --reruns 3 instead of fixing the three flaky tests from A8B.6a, so the build goes green today.

Write a short reply (a few sentences per test) explaining, for each of the three flakes, what a retry would have hidden and who would eventually have met the problem. Then say what you'd do instead for a flaky test you truly can't fix today, and what you would accept retries for, if anything.

## Hints

- For each flake, ask: if the retry passes, is the bug gone, or just not reached this time?
- The token one isn't a test problem at all: what would a user have seen?
- Quarantine means: still running, visibly separate, tracked as a bug with an owner.

## Explanation

A retry turns "sometimes fails" into "reported green", but the cause stays: the order dependence keeps leaking state, the clock bug keeps waiting for a slow machine, and the token rule keeps being broken for real users. Quarantine keeps the build usable without pretending the problem is gone, because each quarantined test stays visible and owned. Retries can be reasonable at the edges you don't control, like a third-party service in a nightly smoke test, as long as every retry is counted and reported.

## Checklist

- For each of the three flakes: what a retry would hide, and who meets it
- What to do instead with a test you can't fix today (quarantine, tracked, still run)
- When, if ever, retries are acceptable, and how to keep them visible
