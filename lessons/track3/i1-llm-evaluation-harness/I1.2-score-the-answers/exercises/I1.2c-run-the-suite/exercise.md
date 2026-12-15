# Run the suite

Run every case through the system under test and the scorers, and print a results table with per-case and overall scores.

## Hints

- The system under test is just a function from question to Answer (text, cited sources, context it saw). That keeps the harness independent of how the bot is built.
- score_case runs the deterministic metrics on every case and the judge only on answerable cases when a judge model is given. run_suite maps it over the dataset.
- summarize averages each metric over the cases that have it. Print a table with one row per case and a MEAN row; test the whole loop with a toy bot built on FakeLLM rules.

## Explanation

This builds on I1.1a, I1.1b, I1.2a and I1.2b. Treating the bot as a plain function means the same harness can test a RAG pipeline, an agent or a hosted endpoint. Note how the toy bot scores 5 out of 15 on refusal: it answers the 2 return questions its rule matches, correctly refuses the 3 refusal cases, and wrongly refuses the other 10. A per-case table is what makes a score actionable; a single average hides which questions broke.

## Checklist

- Run every case through the system under test and the scorers, and print a results table with per-case and overall scores
- The system under test is a plain function, so another bot can be plugged in
- The table shows each case and the overall averages
- pytest passes on a fresh clone
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
