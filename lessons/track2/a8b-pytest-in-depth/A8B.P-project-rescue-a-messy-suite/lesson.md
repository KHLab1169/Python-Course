# Project: rescue a messy suite

Take over a test suite that passes but is slow, order-dependent, copy-pasted and tied to the real date, audit it, restructure it with everything from this chapter, and set up CI that runs a fast tier on every push and the full suite with coverage on main.

## Idea

Most testing work in a job isn't writing a suite from nothing; it's inheriting one. This project starts from the suite in the worked example: twelve tests for a small room-booking library. It passes, so nobody touched it, but it takes most of a second instead of a few milliseconds, fails when one test runs alone, writes a file into whatever folder you run it from, will fail on its own one day because it uses the real date, and repeats the same setup in every test.

**Audit before you change anything.** List each problem, its cause, and what it costs: slow feedback, false alarms, missed bugs. Read the code under test too: here the library already accepts `today` and a `notify` function, and the tests simply don't use them. The cheapest fixes are often the ones the code already allows.

**Organise a large suite like the code.** Split it by what tests need: `tests/unit/` for fast tests of the rules (no files, no network, no sleeping), `tests/integration/` for tests that touch real files or services, each folder with its own `conftest.py` where it needs different fixtures. Use the `src/` layout or a configured `pythonpath` so tests import the package the way users do. Name tests after the behaviour they check (`test_cannot_book_a_day_in_the_past`), and keep **test-data builders** (factory fixtures) next to the tests that use them.

**Tiers in CI.** The fast tier (unit tests, under `-n auto`) runs on every push and pull request, because feedback in under a minute is what makes people run it. The full suite, with integration tests and a coverage gate, runs on pushes to main and before a release. A quarantine job, if you need one, runs separately and never blocks.

## How

- Pa: audit the suite: one line per problem with its cause, its cost, and the fix; then an order of work.
- Pb: `tests/unit/` and `tests/integration/`, `conftest.py` with a fixed `today`, a fake notifier and a factory fixture; tables for the rules; an `integration` marker; `tmp_path` for files.
- Pb: show it passes under `pytest -n auto` and pytest-randomly, and time the fast tier.
- Pc: a GitHub Actions workflow with a fast job on every push and a full job with `--cov-fail-under` on main.

## Common mistakes

**Rewriting everything at once.** Keep the suite passing after every step: move one problem at a time, run it, commit.

**Losing coverage while tidying.** Check the coverage report before and after; a cleaner suite that checks less is a step back.

**Only a fast tier in CI.** The slow tests stop being run and quietly break. Every tier runs somewhere, on a schedule people know.

## Key points

- Audit first: problems, causes, costs, and the fixes the code already allows.
- Unit and integration tests in separate folders, with fixtures where they're needed.
- A fast tier on every push; the full suite and coverage gate on main.
- Keep the suite green after every step of the rescue.
