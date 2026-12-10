# Examples for P3.1

## Worked example: Reading XML with ElementTree

Each element has a tag, attributes you read with get(), and text. Looping over an element gives you its children; findall finds children by tag name.

## Example 1: Walking a site description with ElementTree

The recursion follows the nesting of the XML: a directory adds to the path and goes one level deeper. `iter("page")` searches the whole tree at once, while looping over an element only sees its direct children.

## Example 2: The same document as a stream of SAX events

SAX never builds a tree: it calls `startElement` and `endElement` as it reads, and the handler keeps its own `depth` counter to indent the outline. The same approach works for files far bigger than memory.
