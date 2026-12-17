# Emphasis

Use re.sub to turn *word* into <em>word</em>.

Call the function `emphasise(text)`. It returns the new text.

## Hints

- In a regular expression, * has a special meaning, so write \* to match a real asterisk.
- Use a group in brackets to capture the text between the asterisks, and refer to it in the replacement as \1.
- Make the middle part non-greedy with .+? so that '*a* and *b*' becomes two separate emphasised words instead of one long one.

## Explanation

re.sub finds every match and builds the replacement from it; \1 means 'whatever the first group matched'. Without the ? the pattern is greedy and would match from the first asterisk to the very last one, swallowing the words in between. Use a raw string (r'...') so Python does not treat the backslashes itself.

## Checklist

- Use re.sub to turn *word* into <em>word</em>
- The pattern is a raw string with a non-greedy middle, so '*a* and *b*' gives two <em> elements
- Text without asterisks comes back unchanged
- The code is split into functions with clear names, and has no leftover debug prints
