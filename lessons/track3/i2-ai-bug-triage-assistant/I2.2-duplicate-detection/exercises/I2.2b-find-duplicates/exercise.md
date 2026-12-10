# Find duplicates

Return the top-k most similar earlier reports with similarity scores and a threshold for flagging.

## Hints

- Search with the report's full text, only among reports created before it, and exclude the report itself.
- Return the candidates with their scores and a separate flag that is true when the best score passes a threshold.
- Print the top score for every test report and pick the threshold by eye first; the evaluation exercise measures it properly.

## Explanation

Limiting the search to earlier reports matches how triage works on the day a bug arrives, and excluding the report itself stops it matching its own text with a perfect score. The threshold turns a ranked list into a yes or no flag a human can act on. A common mistake is choosing the threshold on the test set and then reporting test scores as if they were unbiased; with real data, tune it on the training period.

## Checklist

- Return the top-k most similar earlier reports with similarity scores and a threshold for flagging
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
- pytest passes on a fresh clone
