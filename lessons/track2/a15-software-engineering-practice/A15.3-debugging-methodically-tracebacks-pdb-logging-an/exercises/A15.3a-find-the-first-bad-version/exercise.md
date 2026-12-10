# Find the first bad version

git bisect finds the commit that introduced a bug by testing the middle of the range again and again. Write the same search.

first_bad(versions, is_bad):
- versions is a sequence ordered from oldest to newest (it has len() and indexing).
- is_bad(version) returns True for a broken version. Once a version is bad, every later one is bad too.
- Return the first bad version, or None when none is bad (or the sequence is empty).
- Testing a version is slow (think: build and run the test suite), so call is_bad as few times as possible: about log2(n) calls, never the same version twice.

Example: first_bad(["v1", "v2", "v3", "v4"], lambda v: v >= "v3") is "v3".

Edge cases: everything bad gives the first version; a million versions need at most 20 calls.

## Hints

- This is binary search for the boundary between good and bad: keep lo = 0 and hi = len(versions).
- Test the middle version. If it is bad, the first bad one is at mid or earlier (hi = mid); if it is good, it is later (lo = mid + 1).
- When lo reaches hi, that index is the first bad version, unless it equals len(versions), which means nothing was bad.

## Explanation

Because every version after the first bad one is also bad, each test rules out half of the remaining range, so a thousand commits need about ten tests and a million about twenty. That is exactly what git bisect start, git bisect bad, git bisect good do, and git bisect run automates it with a script. The half-open range [lo, hi) avoids the off-by-one mistakes that make hand-written binary searches return the neighbour of the right answer.
