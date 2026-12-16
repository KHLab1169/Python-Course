# Clean and split

Strip templates, code blocks and noise, keep title and body, and make a train and test split by date.

Name the functions `clean_text(body)` and `split_by_date(records, test_fraction=0.25)`, which returns the training records and the test records. Each record has a created_at like 2026-03-01T10:00:00Z.

## Hints

- Write one clean_text function that removes HTML comments, fenced code blocks and URLs with regular expressions, then collapses whitespace.
- Pull the labels apart: the component is the label that matches a known component name, severity comes from a severity: prefix, and the duplicate target comes from a 'Duplicate of #N' line, which you then remove from the text so the model cannot cheat.
- Sort records by created_at and cut at 75 percent. Splitting by date, not at random, mimics real life: you only ever triage new reports using older ones.

## Explanation

Each regular expression removes one kind of noise, and the duplicate note is taken out of the text after it has been read into duplicate_of, otherwise the duplicate detector would score perfectly by reading the answer. Splitting by date keeps the evaluation honest because a real triage tool never sees future reports. A common mistake is a random split, which lets a duplicate and its original land on the wrong sides and inflates the scores.

## Checklist

- Strip templates, code blocks and noise, keep title and body, and make a train and test split by date
- clean_text removes HTML comments, code fences and URLs, each tested
- The split is by date, so no test report is older than the newest training report
- pytest passes on a fresh clone
- The code is split into functions with clear names, and has no leftover debug prints
