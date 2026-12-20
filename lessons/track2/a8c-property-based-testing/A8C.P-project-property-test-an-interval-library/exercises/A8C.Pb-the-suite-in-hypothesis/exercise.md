# The suite in Hypothesis

Rewrite your suite as Hypothesis tests: functions whose names start with test_, each decorated with @given, testing merge_intervals directly. They must all pass on the correct merge_intervals and, between them, catch the same five broken versions as before.

## Hints

- One strategy for every test: st.lists(st.tuples(st.integers(0, 20), st.integers(0, 20)).map(lambda pair: sorted(pair)), max_size=8). max_size keeps lists short; empty lists come up on their own.
- One test per property reads best: input unchanged, sorted and separate, same coverage, idempotent.
- Pass merge_intervals a deep copy wherever you compare with the input afterwards.

## Explanation

The properties are the same; what changes is everything around them. Hypothesis generates the lists, tries the empty list and other simple cases first, and on your computer it shrinks a failure to something like [[0, 1], [1, 2]] and replays it on the next run. Splitting the checks into one test per property also makes the report say which property broke.
