# Word count

Ask for a sentence and print how many words it has, and the sentence with its words joined by hyphens.

## Hints

- sentence.split() gives a list of the words.
- len() of that list is the word count.
- "-".join(words) glues the words together with hyphens.

## Explanation

split and join are opposites: split breaks a string into a list, and join builds a string from a list. join is called on the separator, so "-".join(words) and not words.join("-"), which is the mistake almost everyone makes once.
