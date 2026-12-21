# Generators and shrinking

Build the two pieces that make property-based testing practical: generators you can combine, and a shrinker that turns a messy failing input into a minimal one.

## Idea

A generator is a function from a random source to a value. Generators **compose**: `lists(integers(0, 9), max_size=5)` is a generator built from a generator, and `one_of(a, b)` picks one of several. A small set of these building blocks describes almost any input: lists of records, dictionaries of strings, trees. This is exactly what Hypothesis calls a **strategy**.

Plain uniform randomness is a poor bug-finder. Bugs cluster at the edges: 0, the minimum and maximum, the empty list, one element, repeated values. A uniform draw from -1,000,000 to 1,000,000 almost never hits an exact boundary, so good generators **bias** towards edges, returning a boundary value a good fraction of the time and small values more often than huge ones.

When a property fails, the first counterexample is usually noisy: a list of twelve random numbers, only two of which matter. **Shrinking** simplifies it. Try smaller candidates (remove an element, move a number towards zero) and keep any candidate that still fails. Repeat until no simpler candidate fails. The result is **locally minimal**: every one-step simplification passes. A minimal example like `[0, 0]` usually explains the bug at a glance.

Shrinking needs one discipline: only accept a candidate after checking that it still fails. A shrinker that "simplifies" without checking can produce an input that doesn't fail at all, and then the report points at nothing.

## How

- Generators as closures: `def integers(lo, hi): def gen(rng): ...; return gen`.
- Edge bias: `if rng.random() < 0.1: return rng.choice([lo, hi])`, otherwise a normal draw.
- Shrink a list: try removing each element; try each number at 0, then one step closer to zero.
- Keep a candidate only if `fails(candidate)` is still true; loop until a full pass changes nothing.
- Never change the caller's list: build new candidates.

## Common mistakes

**Uniform randomness only.** Boundaries are where off-by-one bugs live, and a wide uniform range almost never reaches them.

**Using the global `random` instead of the `rng` passed in.** The run is no longer reproducible from its seed.

**Shrinking without re-checking.** Every accepted candidate must still fail.

**Stopping after one pass.** Removing one element can make another removal possible; repeat until nothing changes.

## Key points

- Composable generators describe complex inputs from simple parts.
- Bias generators towards boundaries and small values.
- Shrinking keeps simplifying while the failure persists, down to a locally minimal input.
- Hypothesis's strategies and shrinker are polished versions of these two ideas.
