# Evaluate

Measure recall at 5 on issues labelled as duplicates and compare the two backends.

## Hints

- For every report that has duplicate_of, search its earlier reports and record the rank at which the true original appears, or no rank if it is missing.
- Recall at k is the share of duplicates whose original is in the top k. Mean reciprocal rank averages 1/rank and rewards putting the original first.
- Try to build the SBERT backend inside a try block and print 'skipped' with the install command when the import fails.

## Explanation

Recall at 5 answers the practical question: if a triager looks at five suggestions, how often is the real original among them. MRR adds whether it is near the top. On 13 duplicates every miss moves the score by about 8 points, so treat these numbers as a smoke test and rerun on a few hundred real issues before quoting them on a CV. A common mistake is evaluating against all reports including later ones, which can match a duplicate to its own later duplicate.

## Checklist

- Measure recall at 5 on issues labelled as duplicates and compare the two backends
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
