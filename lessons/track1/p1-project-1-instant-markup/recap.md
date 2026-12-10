# Recap: Project 1: Instant markup

## Summary

- Split a problem into small steps: read lines, group them into blocks, decide what each block is, then write it.
- Generators let you process text one block at a time without loading everything first.
- re.sub with groups and a non-greedy pattern adds inline markup such as emphasis.
- Always escape text with html.escape before putting it into HTML.
- Separating rules (what a block is) from handlers (how it is written) makes new formats cheap to add.

## Functions

| Call | What it does |
| --- | --- |
| sys.stdin | Standard input as a file object, so a program can read text piped into it. |
| yield / yield from | Hand values back one at a time from a generator. |
| re.sub(pattern, repl, text) | Replace matches; repl can be a string with \1 or a function. |
| html.escape(text) | Make text safe to place inside HTML. |
| getattr(obj, name, default) | Look up an attribute or method by its name. |
| all(iterable) | True when every item is true. |
| str.splitlines() / str.strip() | Split text into lines and trim whitespace. |

## Next

Project 2 moves from text to pictures: reading real data from a file and drawing it as a chart.

## Explore further

- Add rules for links: turn https://... into a clickable link and name@example.com into a mailto link.
- Support numbered lists for lines that start with 1., 2. and so on.
- Write a handler that outputs plain text with underlined headings.
- Add a table rule for lines that use | between columns.
