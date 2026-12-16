# Profile it

Profile a deliberately slow function with cProfile and make it 10 times faster.

## Hints

- Do not guess where the time goes. Run the slow function under cProfile and sort the stats by tottime, the time spent inside each function itself.
- Look for a cheap-looking call that runs once per item and does work proportional to the whole input, such as list.count, list.index or x in some_list.
- Replace the repeated scans with one pass that builds a Counter or a set, then assert that the old and new versions return the same result before timing them.

## Explanation

The profile shows nearly all the time inside list.count, called once per word, and each call scans the whole list: quadratic work. Counter counts everything in one pass, which here is more than 1000 times faster. Always assert that the fast version gives the same answer before celebrating the speedup. Note that `word not in result` was also a scan; the profile showed it was not the main cost, which is why you measure before rewriting.

## Checklist

- Profile a deliberately slow function with cProfile and make it 10 times faster
- The profile output that showed the slow call is kept with the change
- The fast version gives the same result and is at least 10 times faster, measured
- The code is split into functions with clear names, and has no leftover debug prints
