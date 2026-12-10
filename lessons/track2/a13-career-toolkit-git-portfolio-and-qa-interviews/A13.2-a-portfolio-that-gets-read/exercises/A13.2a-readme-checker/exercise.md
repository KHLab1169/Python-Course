# README checker

Write readme_report(text) that returns a dictionary with five keys: title, missing, code_blocks, todos and score.

Specification:
- title is True when the first non-empty line, outside code blocks, starts with "# " (one hash and a space).
- missing lists the required sections that have no heading, in this order: install, usage, tests. A heading is a line starting with "## " or "### ". It covers install if its text contains install, usage if it contains usage, example or quick start, and tests if it contains test (case-insensitive).
- Lines inside fenced code blocks (between lines starting with ```) never count as headings or as the title.
- code_blocks is the number of complete fenced blocks (fence lines divided by 2, rounded down).
- todos is the number of lines containing TODO, anywhere.
- score is 100, minus 20 per missing section, minus 20 without a title, minus 10 with no code block, minus 5 per TODO line, and never below 0.

Example: a README with # tool, ## Install, ## Usage, ## Running the tests and two code blocks gives {"title": True, "missing": [], "code_blocks": 2, "todos": 0, "score": 100}.

Edge cases: blank lines before the title are fine; ## Usage inside a code block does not count; an Examples heading counts as usage.

## Hints

- Walk the lines once, flipping an in_code flag on every line that starts with ```; skip lines while it is set.
- Keep the first non-empty line outside code for the title check, and collect the lower-cased text of ## and ### headings.
- Compute the score from the parts, then clamp with max(0, score).

## Explanation

One pass with an in-code flag handles the trickiest rule: headings inside fenced examples must not count. Matching keywords rather than exact headings accepts the many ways people name sections (Installation, Quick start, Running the tests). Clamping the score keeps it meaningful for very poor READMEs.
