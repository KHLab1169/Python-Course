# Another output

Write a second handler that outputs Markdown instead of HTML without changing the rules.

Save your P1.3a program as `markup2.py` and import `Handler` and `Parser` from it. The checks use the model answer of P1.3a as `markup2.py`, with these handler methods: `start_` and `end_` for `document`, `title`, `heading`, `list`, `listitem` and `paragraph`, and `sub_emphasis(match)`.

## Hints

- Write MarkdownHandler as a subclass of Handler, in a new file that imports Handler and Parser from your P1.3a program.
- Markdown uses '# ' for the title, '## ' for headings, '- ' for list items and *word* for emphasis. Paragraphs just need a blank line after them.
- Only the handler methods change. If you find yourself editing a rule or the parser, the design is leaking.

## Explanation

Because the base Handler ignores kinds it has no method for, the Markdown handler only defines what Markdown needs; there is no start_document, for example. The rules call the same start, end and sub methods as before, so the output changes with no change to the rules. If the import fails, check that markup2.py is in the same folder.

## Checklist

- Write a second handler that outputs Markdown instead of HTML without changing the rules
- No rule and no parser code changed: only the new MarkdownHandler
- The output uses # for the title, ## for headings, - for list items and *word* for emphasis
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
