# Clean answers

Ask a yes or no question and accept '  YES ', 'y', 'No' and similar variations by stripping and lowering the text.

## Hints

- strip() removes the spaces around the answer.
- lower() makes 'YES' and 'Yes' both become 'yes'.
- Check whether the cleaned answer is in the list ["y", "yes"].

## Explanation

Calling strip and then lower cleans the text in one line, because each method returns a new string that the next method works on. Comparing raw input directly is a common bug: '  YES ' is not equal to 'yes' until it is cleaned.
