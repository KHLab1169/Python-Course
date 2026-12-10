# Word lengths

Use a dictionary comprehension to map each word in a sentence to its length.

## Hints

- sentence.split() gives you a list of the words (string methods, lesson 3.4).
- A dictionary comprehension uses braces and a key: value pair: {key: value for name in sequence}.
- {word: len(word) for word in sentence.split()}

## Explanation

Dictionary keys are unique, so 'simple', which appears twice, ends up as one key. That is fine here because both copies have the same length. Using square brackets instead of braces would make a list, which needs a different expression.
