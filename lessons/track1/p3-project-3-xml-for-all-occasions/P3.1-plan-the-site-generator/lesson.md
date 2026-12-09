# Plan the site generator

Design website.xml with folders and pages, and meet two ways to read XML: ElementTree and the event-based SAX parser.

## Idea

The third project builds a small website from a single **XML** file that describes its structure: folders contain pages, and pages contain HTML. XML is a markup format of nested **elements** with tags, attributes and text, like HTML but with tags you choose. Designing `website.xml` first (which elements, which attributes) is the key planning step, because the code will mirror that structure.

Python offers two ways to read XML. **ElementTree** loads the whole document into a tree of elements you can walk, search and modify: easy, and fine for files that fit in memory. **SAX** is **event-based**: the parser reads the file from start to end and calls your methods as it meets each start tag, piece of text and end tag. It uses almost no memory, which suits huge files, but you must keep track of where you are yourself.

The site generator is a good fit for both, which is why the project builds it twice: first with ElementTree, then with SAX.

## How

- Design the XML: `<website>`, `<directory name="...">`, `<page name="..." title="...">` containing HTML.
- ElementTree: `ET.parse("website.xml")` or `ET.fromstring(text)`; `root.tag`, `elem.attrib`, `elem.get("name")`, `elem.text`.
- Loop over children with `for child in elem`; search the whole tree with `elem.iter("page")`.
- SAX: subclass `ContentHandler`, override `startElement`, `characters`, `endElement`.
- Choose ElementTree for convenience, SAX for very large documents.

## Common mistakes

**Reading XML with string methods.** Nesting and attributes make that fragile. Use a parser.

**Forgetting that `elem.text` is only the text before the first child.** Use `ET.tostring(elem)` or `itertext()` for mixed content.

**Using SAX for a small file you need to search.** ElementTree is simpler; SAX is for streaming large files.

## Key points

- Design the XML structure first; the code mirrors it.
- ElementTree loads a tree you can walk and search.
- SAX streams events to your handler and uses little memory.
- Recursion is the natural way to walk nested structures.
