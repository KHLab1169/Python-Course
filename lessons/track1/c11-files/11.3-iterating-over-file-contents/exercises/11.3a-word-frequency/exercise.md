# Word frequency

Count how often each word appears in a text file and print the five most common.

## Hints

- Loop over the file line by line, lower-case each line and split it into words.
- Strip punctuation from each word with word.strip(".,!?;:\"'") so "cat." and "cat" count as the same word.
- collections.Counter counts for you: update it with each line's words, then call most_common(5).

## Explanation

Lower-casing makes "The" and "the" one word, and stripping punctuation does the same for "cat." and "cat". Reading line by line keeps memory use small. Ties in most_common keep the order in which words were first seen.
