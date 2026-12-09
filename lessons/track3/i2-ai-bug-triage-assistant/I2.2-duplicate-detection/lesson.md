# Duplicate detection

Represent reports as vectors, find the most similar earlier reports, and measure how often the true duplicate is in the top results.

## Idea

**Duplicate detection** asks: which earlier reports describe the same problem as this new one? It is a search problem. Represent each report as a **vector**, then rank earlier reports by **cosine similarity** to the new one: the cosine of the angle between two vectors, 1 for identical direction and 0 for nothing in common, which ignores length so a short report can still match a long one.

Start with **TF-IDF**: each dimension is a word (or word pair), weighted up when it is frequent in this report and down when it is common across all reports, so "crash" and "save" count more than "the" or "app". It is fast, transparent and needs no model. Its weakness is vocabulary: "cannot sign in" and "login fails" share no words. **Embeddings** from a sentence-embedding model map texts with similar meaning to nearby vectors and fix much of that, at the cost of a model dependency.

Measure honestly with **recall@k**: for each report in the test set that has a known duplicate, is the true original among the top k suggestions? A triager scans the top 5, so recall@5 is the metric that matters. Also look at the misses one by one; they tell you whether the problem is vocabulary, noise in the text, or reports that are only loosely related.

## How

- Vectorise earlier reports (TF-IDF fitted on training data only).
- For a new report: cosine similarity to all earlier reports; return the top k with scores.
- Only compare against reports created before the new one.
- Metric: recall@k over test reports with known duplicates; report @1, @3, @5.
- Inspect misses; try embeddings or text cleaning and compare recall.

## Common mistakes

**Fitting the vectoriser on test data.** It leaks information. Fit on training reports only.

**Comparing with reports created later.** Impossible in real use. Only search earlier reports.

**Reporting only accuracy@1.** Triagers scan several suggestions; report recall@3 and @5.

## Key points

- Duplicate detection = vector search ranked by cosine similarity.
- TF-IDF is fast and transparent; embeddings capture meaning across wording.
- Search only earlier reports; fit only on training data.
- Measure recall@k and study the misses.
