# Lists

Add support for list items, so consecutive lines starting with - become a ul list.

## Hints

- Decide what a list block looks like: every line in the block starts with '- '.
- For such a block, output <ul>, then one <li> per line with the '- ' removed, then </ul>.
- Check for a list block before the paragraph case in your if/elif chain, so list blocks are not turned into paragraphs.

## Explanation

all() returns True only when every line passes the test, which is exactly the rule for a list block. Yielding the list of lines instead of one joined string makes the per-line work easy. A common mistake is testing for the list after the paragraph case, so the paragraph branch catches everything first.

## Checklist

- Add support for list items, so consecutive lines starting with - become a ul list
- A block whose lines all start with '- ' becomes one <ul> with an <li> per line, the '- ' removed
- A block with only some lines starting with '- ' is still a paragraph
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
