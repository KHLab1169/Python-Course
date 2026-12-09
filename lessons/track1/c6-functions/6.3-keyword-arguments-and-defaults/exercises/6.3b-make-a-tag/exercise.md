# Make a tag

Write tag(text, name='p') that returns strings like '<p>text</p>'.

## Hints

- The tag name has a default of 'p', so it goes second with name='p'.
- Build the string with an f-string: an opening tag, the text, and a closing tag with a slash.
- Return f'<{name}>{text}</{name}>'.

## Explanation

The default covers the most common case, so most calls stay short. Using the same name in both tags guarantees they always match.
