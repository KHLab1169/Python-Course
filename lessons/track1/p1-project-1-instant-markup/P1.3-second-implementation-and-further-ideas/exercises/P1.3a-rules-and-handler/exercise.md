# Rules and handler

Rewrite the converter with a Handler class (start, end and sub methods) and Rule classes for heading, title, list item and paragraph.

## Hints

- Split the job in two. Rules answer 'is this block a heading, a list item, a paragraph...?' Handlers answer 'how do I write a heading in HTML?'.
- Give Handler generic start(kind), end(kind) and sub(kind) methods that use getattr to find start_title, end_list and so on. The HTML subclass then only needs small methods that print tags.
- Give each rule a condition(block) test and an action(block, handler) method. Try the rules in order and stop at the first one whose action returns True; put the paragraph rule last as the catch-all. A list needs opening and closing, so let a list rule watch every block and track whether it is inside a list.

## Explanation

Rules and handlers are independent: adding a new block type means adding a rule, and adding a new output format means adding a handler, without touching the parser loop. The list rule returns False so the item rule still runs after it. A common mistake is forgetting to close a list that is the last thing in the file, which is why the parser calls the list rule once more at the end.

## Checklist

- Rewrite the converter with a Handler class (start, end and sub methods) and Rule classes for heading, title, list item and paragraph
- The parser loop knows nothing about HTML: only the handler prints tags
- The output is the same as the P1.2 converter's for the same text
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
