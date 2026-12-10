# Top-k

Return the 3 longest words in a text using heapq.nlargest. Compare with sorted(...)[:3].

## Hints

- Split the text into words and strip punctuation; drop duplicates so a repeated long word counts once.
- heapq.nlargest(3, words, key=len) returns the three longest.
- Compare it with sorted(words, key=len, reverse=True)[:3]; on equal lengths both keep first-seen order.

## Explanation

nlargest keeps only k candidates in a small heap, so it costs about O(n log k) instead of O(n log n) for a full sort. For a handful of words the difference is invisible; it matters for millions of items with a small k. Without removing duplicates, the same long word could take two of the three places.
