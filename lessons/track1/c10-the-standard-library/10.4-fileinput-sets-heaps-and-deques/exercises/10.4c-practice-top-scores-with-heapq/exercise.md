# Practice: Top scores with heapq

Write top_n(scores, n) that returns the names of the n highest scores, highest first, using heapq.

Specification:
- scores is a dictionary of name to score.
- Return a list of names, highest score first; equal scores are ordered alphabetically by name.
- If n is larger than the number of names, return them all.

Examples:
- top_n({"ada": 90, "ben": 75, "cy": 95}, 2) returns ["cy", "ada"]

Edge cases: ties: top_n({"zoe": 80, "amy": 80, "bo": 70}, 2) returns ["amy", "zoe"]; n = 0 returns [].

## Hints

- heapq.nlargest(n, items, key=...) and heapq.nsmallest(n, items, key=...) find the top n without sorting everything.
- A key of (-score, name) puts high scores first and breaks ties alphabetically with nsmallest.
- scores.items() gives (name, score) pairs.

## Explanation

A tuple key handles two ordering rules at once: negating the score makes higher come first, and the name decides ties. heapq finds the top n efficiently, which matters for big inputs.
