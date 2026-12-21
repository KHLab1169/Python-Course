# Check top-k against an oracle

top_k(xs, k) should return the k largest items of the list xs, largest first, keeping repeats. A fast version is hard to get right; a slow one is easy: sorted(xs, reverse=True)[:k].

Write check_top_k(top_k), which compares top_k with that slow version on many generated lists and values of k, and raises AssertionError on the first difference. For a correct top_k, it returns without raising.

Your check runs against heapq.nlargest and six broken versions. Make sure your inputs include repeats, negative numbers, k = 0, k larger than the list, and lists longer than five items. Use random.Random with a fixed seed.

## Hints

- Write oracle(xs, k) as the slow, obvious version, and assert list(top_k(xs, k)) == oracle(xs, k).
- Draw values from a small range around zero (repeats and negatives), list lengths from 0 to about 8, and k from 0 to about 10.
- Pass top_k a copy of the list, in case it changes its argument.

## Explanation

The oracle does all the thinking: you never have to work out by hand what the answer should be. The generator decides which bugs you reach: the ones here only appear with repeats, negatives, an empty answer, a k that overshoots, or a longer list. A careful example-based test needs a hand-picked case for each; a property with a well-shaped generator gets them all.
