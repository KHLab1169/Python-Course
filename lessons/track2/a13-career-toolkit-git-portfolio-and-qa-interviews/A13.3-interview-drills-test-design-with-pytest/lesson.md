# Interview drills: test design with pytest

Answer the test-design questions QA automation interviews ask: equivalence classes and boundaries, fixtures, parametrize, fakes versus mocks, and proving that your tests would catch real bugs.

## Idea

QA automation interviews test judgement more than syntax. Expect questions like "how would you test this function?", "what is a good test?", "fixture or setup method?", "mock or fake?" and "how do you know your tests are good?". The strongest answers follow a method and show it with an example.

To design tests for a function or feature, start from the specification: split inputs into **equivalence classes** (values the code should treat the same), then test the **boundaries** between them, where off-by-one bugs live, plus error cases and one or two representative values. For a parcel price that changes above 1 kg, the interesting values are 1, just above 1, a partial kilogram, the maximum and just beyond it. In pytest, `@pytest.mark.parametrize` turns that table into readable test cases, fixtures provide shared setup with cleanup, and `pytest.raises` checks errors.

"How do you know your tests are good?" has a better answer than coverage: **mutation testing**. Introduce a small bug (change `>=` to `>`, `ceil` to `floor`, double to add) and check that at least one test fails. A surviving mutant points at a missing test. Tools like mutmut automate it; doing it by hand for a few critical functions is a strong interview story.

## How

- Equivalence classes from the specification, then boundaries, errors and representative values.
- `@pytest.mark.parametrize` for tables of cases with readable ids.
- Fixtures for shared setup (with `yield` for cleanup); fakes over mocks where possible.
- `pytest.raises(ValueError, match="...")` for error cases.
- Check tests against deliberate bugs (mutation testing) for critical code.

## Common mistakes

**Testing only typical values.** Bugs hide at boundaries; test both sides of every limit.

**Mocking everything.** Tests then check implementation details and break on refactors; prefer fakes and outcomes.

**Equating coverage with quality.** Lines that ran were not necessarily checked; mutation testing tells you.

## Key points

- Classes, boundaries, errors, representative values.
- parametrize for tables, fixtures for setup, raises for errors.
- Fakes check outcomes; mocks check interactions.
- A test suite is good if it fails when the code is broken.
