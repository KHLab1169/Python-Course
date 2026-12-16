# HTML report

Generate an HTML report showing scores, the worst cases and diffs against the baseline.

Build the page in `render_html(summary, baseline, results)`. The summary and the baseline map each metric to its mean score, and the baseline is None the first time. Each result has case_id, question, answer, scores (a dictionary from metric to score) and note. It returns the page as one text.

## Hints

- Build the page as one string with inline CSS, so the report is a single file you can upload as a CI artifact or open from a pull request.
- Show the summary table with a column for the change against the baseline, coloured up or down. Then list the worst cases by mean score, with question, answer and the judge's reason.
- Escape every piece of text that came from the model or the dataset with html.escape. Model answers can contain angle brackets, and an unescaped one breaks or hijacks the page.

## Explanation

This builds on I1.2c. A report people actually open is what turns evaluation numbers into decisions: the diff column answers 'did this change help?' and the worst-cases table answers 'what do I fix next?'. Escaping is not optional, because model output is untrusted text. Put the HTML file in your CI artifacts so reviewers can open it from the pull request.

## Checklist

- Generate an HTML report showing scores, the worst cases and diffs against the baseline
- The report is one file with inline CSS, showing the change against the baseline in the summary
- Text from the model is escaped, so HTML in an answer can't break the page
- pytest passes on a fresh clone
- The code is split into functions with clear names, and has no leftover debug prints
