# Page title

Fetch a web page with urllib.request and print the text between <title> and </title>.

## Hints

- urlopen() gives you a response; read() returns bytes, so decode them to get a string.
- Use str.find() to get the positions of '<title>' and '</title>'.
- Slice from just after the opening tag (start + len('<title>')) up to the closing tag, then strip() the spaces.

## Explanation

find() gives positions, and slicing between them pulls out the title. Forgetting to add len('<title>') leaves the tag itself in the result. Real projects use an HTML parser instead (chapter 15), because pages can write the tag in capitals or put attributes on it.
