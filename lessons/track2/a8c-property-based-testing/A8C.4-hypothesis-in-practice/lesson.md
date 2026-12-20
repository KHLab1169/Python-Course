# Hypothesis in practice

The real tool: `@given` and strategies, `assume` and `filter`, pinning known cases with `@example`, settings, and what Hypothesis does when it finds a bug.

## Idea

Hypothesis packages everything from the last two lessons. **Strategies** (`st.integers()`, `st.text()`, `st.lists(...)`) are composable generators with good edge-case bias built in. `@given(...)` turns a test function into a property: Hypothesis calls it many times (100 by default) with generated arguments. When a call fails, it **shrinks** the input to a minimal failing example and reports it as a "Falsifying example". It also saves failures in a local **example database** (the `.hypothesis` folder) and replays them first on the next run, so a bug you just found doesn't vanish when you rerun.

Shape inputs with strategy arguments first: `st.integers(min_value=0)`, `st.text(alphabet=" \tab", max_size=10)`, `st.lists(..., min_size=1, unique=True)`. An alphabet of troublemakers is often what makes a bug reachable at all. When a constraint can't be expressed in the strategy, `assume(condition)` inside the test, or `.filter(...)` on the strategy, discards examples that don't apply. Use them sparingly: if most examples are thrown away, Hypothesis complains with a health check, because the test is no longer testing much.

Random search can't promise to hit one specific value. When a bug report names an input, or you know a value that once broke things, pin it with `@example(...)`: it runs every time, before the generated examples, as a permanent regression test. `@settings(max_examples=500)` asks for more examples on a critical property; `deadline=None` switches off the per-example time limit for slow code.

In this course's editor, a small stand-in for Hypothesis runs your tests: it supports `given`, `assume`, `example`, `settings` and the common strategies, but doesn't shrink. On your computer, `pip install hypothesis` gives you the real thing, and the same tests run under pytest unchanged.

## How

- `from hypothesis import given, assume, example, settings, strategies as st`.
- `@given(st.lists(st.integers()))` above `def test_...(xs):`; several arguments: `@given(st.text(), st.integers(0, 10))` or by name, `@given(n=st.integers())`.
- Shape the input in the strategy (`min_value`, `alphabet`, `min_size`) before reaching for `assume`.
- `@example(31_536_000)` above `@given` pins a known case; it always runs.
- `@settings(max_examples=500, deadline=None)` to tune; `.map(f)` and `.filter(pred)` to transform strategies.

## Common mistakes

**Filtering away most inputs.** `assume(len(set(xs)) == len(xs))` on random lists rejects nearly everything; use `st.lists(..., unique=True)` instead.

**Default strategies that can't reach the bug.** Plain `st.text()` rarely produces three spaces in a row; an alphabet like `" \t\nab"` produces them constantly.

**Deleting the `.hypothesis` folder to make a failure go away.** The failure is real; fix it, and pin it with `@example`.

**Comparing floats exactly.** Generated floats include NaN, infinities and rounding traps; use `allow_nan=False`, bounds, or a tolerance.

## Key points

- `@given` plus strategies turns a test into a property checked on many inputs, with shrinking.
- Shape inputs in the strategy; use `assume` and `filter` for the rest, sparingly.
- `@example` pins known cases as permanent regressions.
- Failures are saved and replayed, so they don't disappear between runs.
