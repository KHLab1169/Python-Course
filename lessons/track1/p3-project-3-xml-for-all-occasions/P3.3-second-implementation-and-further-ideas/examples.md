# Examples for P3.3

## Worked example: Watching SAX events go by

SAX never builds a tree. It reads the file from top to bottom and calls your methods as tags open and close, so it can handle files far bigger than your memory.

## Example 1: A dispatching SAX handler

Tag names select the methods to call, so the handler reads almost like the XML itself. The folder stack grows on `<directory>` and shrinks on `</directory>`, which gives each page its path. Collecting into a dictionary instead of files keeps the example short.

## Example 2: Two passes for navigation

The first pass (here, the list) knows every page; the second builds each page's menu. Links from inside `recipes/` need `../` to climb back up, and the current page is shown in bold instead of linking to itself.
