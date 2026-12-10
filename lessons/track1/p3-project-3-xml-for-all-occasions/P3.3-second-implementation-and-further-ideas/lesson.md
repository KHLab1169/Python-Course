# Second implementation and further ideas

Rebuild it with a SAX handler that dispatches to methods named after the tags, and add navigation.

## Idea

The second implementation rebuilds the generator with a **SAX** handler. Instead of walking a tree, the handler reacts to events as the parser reads the file: a `directory` start tag means "create and enter a folder", a `page` start tag means "open a new file", text and inner tags inside a page are copied into that file, and the matching end tags close the file or leave the folder.

To keep the handler tidy, it **dispatches** events to methods named after the tags: `startElement("page", ...)` calls `start_page`, `endElement("directory")` calls `end_directory`, and tags without a method are passed through as HTML. This is the same `getattr` dispatch trick as in project 1, and it makes adding a new tag a matter of adding a method.

With the basics working, add **navigation**: each page should link to the others. That needs to know every page before writing any of them, so it suggests a two-pass design: first collect the list of pages, then generate them with a menu. Simple passes that each do one job are easier to get right than one clever pass.

## How

- Override `startElement`, `endElement`, `characters`; dispatch with `getattr(self, "start_" + name, None)`.
- Keep a stack of folder names (a list you append to and pop from) to know the current path.
- While inside a page, write passthrough tags and text straight to the open file.
- Escape text with `xml.sax.saxutils.escape` when writing it back out.
- For navigation, collect page paths in a first pass, then generate with links in a second.

## Common mistakes

**Assuming `characters` is called once per text block.** SAX may split text into several calls. Append pieces rather than replacing.

**Forgetting to escape text you write back out.** An `&` in the source would break the HTML.

**Doing navigation in one pass.** Early pages cannot link to pages not yet seen. Collect first, then generate.

## Key points

- A SAX handler reacts to start tags, text and end tags as the file is read.
- Dispatch events to methods named after tags with `getattr`.
- A stack tracks the current folder path.
- Use separate passes when one job needs the results of another.
