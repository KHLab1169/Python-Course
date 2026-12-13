# Flaky tests

Recognise the usual causes of tests that pass and fail without any change to the code (order, time, randomness, shared state and timing), reproduce a failure on purpose with node ids, pytest-randomly and pytest-repeat, and fix the cause instead of retrying until green.

## Idea

A **flaky** test sometimes passes and sometimes fails on the same code. One flaky test in a suite of a thousand is enough to teach everyone that a red run "is probably nothing", and then real failures get ignored too. Flakiness is a bug, usually in the test, sometimes in the code, and it nearly always comes from one of five causes.

**Order.** A test depends on something an earlier test left behind (a module-level cache, a row in a database, a changed environment variable) or is broken by it. It passes in the full run and fails alone, or the other way round. **pytest-randomly** shuffles the test order on every run and prints the seed it used, so order problems surface early, and `--randomly-seed=1234` (the printed seed) repeats the exact order.

**Time.** Code that reads the real clock behaves differently at midnight, at the end of a month, when daylight saving changes, or on a slow CI machine where a "within one second" check takes 1.2 seconds. Pass the time in (A8.3's fake clock), and never `sleep` to wait for something: wait for the condition, with a timeout.

**Randomness.** A test of code that uses `random` without a fixed seed checks a different case on every run, so a rare case fails rarely. Give the code a `random.Random(seed)` object to use, so the test controls it.

**Shared state and resources.** Files in the working folder, fixed ports, a shared test database, global singletons: anything two tests or two parallel workers both touch. Lesson 5's fixes apply.

**Timing and concurrency.** Threads, async code and network calls finish in an order you don't control. A test that checks a result "after a moment" races the code under test. Wait on an event or a future, and mock the network.

**Reproduce first, then fix.** Run the test alone by node id, then with the rest; run it many times with **pytest-repeat** (`--count 50`, or `-x` to stop at the first failure); shuffle with pytest-randomly; run it under `-n auto`. A flaky test that fails reliably is half fixed: now you can see the cause.

**Retrying hides the bug.** Plugins such as pytest-rerunfailures run a failed test again and report it green if a retry passes. That keeps the build green while the race, the leak or the clock bug stays in the code, and users meet it in production. If a test truly can't be fixed today, **quarantine** it: mark it (for example `@pytest.mark.quarantine`), run the quarantined tests separately so they can't block anyone, and track each one as an open bug.

## How

- Alone vs together: `pytest "tests/test_a.py::test_x"` and then `pytest tests/`.
- `pip install pytest-randomly`: the order is shuffled every run; repeat one with `--randomly-seed=N`; switch it off with `-p no:randomly`.
- `pip install pytest-repeat`: `pytest --count 50 -x path::test_x`.
- Time: pass `now` (or a clock object) in; replace `sleep` with waiting for a condition with a timeout.
- Randomness: pass a `random.Random(seed)` in, or seed it in a fixture.
- Quarantine: register a marker, run `-m "not quarantine"` in the main build and `-m quarantine` separately, with a bug link in the reason.

## Common mistakes

**Adding a retry.** The run goes green and the bug stays. Find the cause.

**Adding a longer sleep.** It makes the test slower and only rarer to fail. Wait for the condition instead.

**Fixing the symptom in the test only.** Sometimes the flake is a real bug: a race in the code, a cache that leaks between users. Ask whether a user could hit it before deciding the test is wrong.

**Deleting the test.** A flaky test usually guards something real. Quarantine it and fix it rather than losing the check.

## Key points

- Flaky = passes and fails on the same code; usually order, time, randomness, shared state or timing.
- Reproduce with node ids, pytest-randomly (with the printed seed) and pytest-repeat.
- Pass time and randomness in; wait for conditions instead of sleeping.
- Don't hide flakes with reruns; quarantine and track the ones you can't fix yet.
