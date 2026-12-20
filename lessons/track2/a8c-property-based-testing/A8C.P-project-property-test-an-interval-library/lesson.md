# Project: property-test an interval library

Write a property suite for a function that merges overlapping intervals, prove it catches five planted bugs, then move it to Hypothesis and into CI.

## Idea

Merging intervals is a classic: booking systems merge busy times, log tools merge time ranges, editors merge selections. `merge_intervals([[5, 8], [1, 3], [2, 4]])` should give `[[1, 4], [5, 8]]`: sorted, with overlapping (and touching) intervals combined. It is short to write and easy to get subtly wrong, which makes it perfect for property-based testing.

No single property describes it, but a few together do. The output is **sorted** and has **no overlaps or touches** between neighbours. It **covers exactly the same points** as the input: nothing lost, nothing added. Merging is **idempotent**: merging the output again changes nothing. And the function must **not change its argument**.

"Covers the same points" needs care with touching intervals: `[1, 2]` and `[3, 4]` cover the same whole numbers as `[1, 4]`, but they don't touch, so they must stay separate. Checking every half-step (1, 1.5, 2, 2.5 and so on) tells the two apart.

You'll build the suite twice: first by hand with a seeded generator, to see every moving part, then with Hypothesis, which gives you shrinking and much better reports. A suite is only trustworthy once you've seen it fail: run it against deliberately broken versions, one per kind of bug, and make sure each is caught.

## How

- Generate lists of 0 to about 8 intervals with small integer endpoints, `[a, b]` with `a <= b`, so overlaps, touches and containment are common.
- Properties: sorted and separated (`next_start > previous_end`), same coverage on half-steps, idempotent, input unchanged.
- Copy the input before calling, and compare afterwards to catch mutation.
- Hypothesis: `st.lists(st.tuples(st.integers(0, 20), st.integers(0, 20)).map(lambda p: sorted(p)), max_size=8)`.
- Keep the broken versions next to the suite, and check the suite fails on each one.

## Common mistakes

**Checking only sortedness and non-overlap.** A function that returns `[]` passes both. Coverage is the property that pins the result down.

**Whole-number coverage only.** It can't tell touching intervals from separate ones.

**Wide random endpoints.** Intervals from 0 to a million rarely overlap; small ranges make every case appear.

**Not checking for mutation.** Sorting the caller's list in place is a real and common bug.

## Key points

- Several properties together describe merging: order, separation, coverage, idempotence, no mutation.
- Half-step coverage distinguishes touching from separate intervals.
- Small generated ranges reach overlaps, touches and containment constantly.
- A suite proves itself by failing on each planted bug.
