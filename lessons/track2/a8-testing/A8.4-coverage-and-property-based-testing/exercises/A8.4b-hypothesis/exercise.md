# Hypothesis

Write properties: sorting is idempotent, reversing twice is identity, JSON round-trips.

## Hints

- A property is a statement true for every input: sorting twice equals sorting once, reversing twice gives the original list.
- @given(st.lists(st.integers())) passes a generated list to your test. Start with that, then try st.text() and other strategies.
- For JSON, build values with st.recursive from none, booleans, integers, finite floats and text, combined with lists and string-keyed dictionaries. Exclude NaN: NaN != NaN, so it can never round-trip by equality.

## Explanation

Property tests find inputs you would not think to write: empty lists, huge integers, unusual Unicode. The JSON test shows a typical discovery: generated floats include NaN, which breaks equality, and generated dictionaries need string keys because JSON turns other keys into strings. Pair weak properties with stronger ones; sorted being idempotent would also pass for a function that returns an empty list, which is why the second test checks order and contents.

## Checklist

- Write properties: sorting is idempotent, reversing twice is identity, JSON round-trips
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
