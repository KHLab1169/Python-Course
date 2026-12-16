# Parse a feed

Parse a saved RSS file with ElementTree and print each item's title and link.

## Hints

- An RSS file has a <channel> element containing several <item> elements. Each item has <title>, <link> and usually <pubDate> children.
- Parse the file with ET.parse, then loop over root.iter('item').
- item.findtext('title') returns the text of the title child (or None if missing), which is shorter than item.find('title').text.

## Explanation

findtext reads the text of a child element by path, so 'channel/title' reaches the feed's own title in one step. Using iter('item') rather than looping over root keeps the code working whether or not the items are wrapped in a channel. Real feeds sometimes miss a field; findtext returns None instead of crashing.

## Checklist

- Parse a saved RSS file with ElementTree and print each item's title and link
- Every item's title and link are printed
- An item without a link prints a placeholder instead of crashing
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
