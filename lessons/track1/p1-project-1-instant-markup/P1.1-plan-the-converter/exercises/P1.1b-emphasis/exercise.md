# Emphasis

Use re.sub to turn *word* into <em>word</em>.

## Hints

- In a regular expression, * has a special meaning, so write \* to match a real asterisk.
- Use a group in brackets to capture the text between the asterisks, and refer to it in the replacement as \1.
- Make the middle part non-greedy with .+? so that '*a* and *b*' becomes two separate emphasised words instead of one long one.

## Explanation

re.sub finds every match and builds the replacement from it; \1 means 'whatever the first group matched'. Without the ? the pattern is greedy and would match from the first asterisk to the very last one, swallowing the words in between. Use a raw string (r'...') so Python does not treat the backslashes itself.

## Checklist

- Use re.sub to turn *word* into <em>word</em>
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
