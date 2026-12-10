# Word frequency

Find the five most common words in a paragraph, ignoring case and punctuation, using a plain dict.

## Hints

- Lowercase the text, split on whitespace, then strip punctuation from each word with word.strip(string.punctuation).
- Count with counts[word] = counts.get(word, 0) + 1.
- sorted(counts, key=counts.get, reverse=True) orders the words by their count; take the first five.

## Explanation

strip() only removes punctuation at the ends, so 'better.' becomes 'better' while an apostrophe inside a word survives. key=counts.get sorts the words by their count. sorted() is stable, so words with equal counts keep the order they first appeared.
