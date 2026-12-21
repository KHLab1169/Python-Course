# Properties by hand

Generate inputs with a seeded random generator, check a property on each, and report the first counterexample, with nothing but the standard library.

## Idea

An example-based test says "for this input, expect that output". A **property** says something that must be true for every input: the output of a sort is in order and has the same items as the input; decoding what you encoded gives the original back; a discount never makes a price negative. Property-based testing checks such a statement on many generated inputs, and a single input where it fails, a **counterexample**, is a bug report.

Before reaching for a library, it helps to see how little machinery this needs. A **generator** is a function that takes a random source and returns one input. A loop draws a few hundred inputs, checks the property on each, and stops at the first failure. Seeding the random source (`random.Random(0)`) makes the run reproducible: the same seed draws the same inputs, so a failure can be replayed and debugged.

The hard part is not the loop but the property. "The output of `sort` is sorted" is true of a function that returns `[]` every time. A good set of properties pins the behaviour down from several sides: ordered, the same length, the same items with the same counts. Each property catches bugs the others miss, so check them together.

Generated inputs only find bugs they can reach. Random lists of numbers between 0 and 1000 rarely contain duplicates or negatives; if the bug lives there, the generator has to go there. Make generators produce small values, repeats, empty inputs and extremes on purpose.

## How

- A generator: `def small_lists(rng): return [rng.randint(-5, 5) for _ in range(rng.randint(0, 8))]`.
- `rng = random.Random(seed)` once, then draw every input from it, so a run can be repeated exactly.
- Check several properties at once: `result == sorted(result)`, `Counter(result) == Counter(xs)`.
- Report the counterexample in the assertion message, so the failure explains itself.
- Bias inputs towards trouble: small ranges give duplicates, include empty and negative values.

## Common mistakes

**One weak property.** "The result is sorted" passes for a function that returns an empty list. Combine properties until together they describe the behaviour.

**Unseeded randomness.** A failure you can't reproduce is hard to fix. Seed the generator and print the seed or the failing input.

**Inputs that never reach the bug.** Wide ranges and long lists look thorough but rarely produce duplicates, empties or boundaries. Use small ranges and sizes.

**Restating the implementation.** A property computed the same way as the code under test agrees with every bug in it. Test a different truth.

## Key points

- A property is a statement true for all inputs; a counterexample is a failing input.
- A seeded random source makes generated tests reproducible.
- Several complementary properties pin behaviour down; one rarely does.
- Generators must be designed to reach edge cases.
