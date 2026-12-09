# Weekly challenge: The most common words

This challenge mixes chapter 6: a function with a default argument, a dictionary of counts, and sorted() with a key.

Write top_words(text, n=3) that returns the n most common words in text as a list of (word, count) tuples.

Specification:
- Words are separated by whitespace; compare them in lower case.
- Remove the characters .,!? from both ends of each word, and skip words that end up empty.
- Sort by count, highest first; for equal counts, alphabetically.

Examples:
- top_words("the cat and the hat. The end!") returns [("the", 3), ("and", 1), ("cat", 1)]
- top_words("b a b a c", 2) returns [("a", 2), ("b", 2)]

Edge cases: an empty text returns []; n larger than the number of words returns them all.

## Hints

- Count with a dictionary: counts[word] = counts.get(word, 0) + 1.
- word.strip(".,!?") removes those characters from both ends only.
- sorted(counts.items(), key=lambda pair: (-pair[1], pair[0])) sorts by count descending, then word ascending.

## Explanation

A key that returns a tuple sorts by its first item, then breaks ties with the second. Negating the count gives highest-first without reverse=True, which would also reverse the alphabetical tie-break.
