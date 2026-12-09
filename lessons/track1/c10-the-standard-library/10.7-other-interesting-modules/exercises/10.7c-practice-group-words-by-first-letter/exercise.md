# Practice: Group words by first letter

Write group_by_letter(words) that groups words by their first letter, using collections.defaultdict.

Specification:
- Keys are lower-case first letters; values are the words with that first letter, sorted case-insensitively.
- Return a plain dict (convert the defaultdict) with keys in alphabetical order.
- Empty strings are skipped.

Examples:
- group_by_letter(["banana", "Apple", "avocado", "cherry"]) returns {"a": ["Apple", "avocado"], "b": ["banana"], "c": ["cherry"]}

Edge cases: an empty list returns {}; the result's type is dict, not defaultdict.

## Hints

- defaultdict(list) creates an empty list the first time a key is used.
- Use word[0].lower() as the key and skip empty strings.
- Build the final dict with sorted keys and sorted(group, key=str.lower) for each value.

## Explanation

defaultdict removes the "is this key there yet?" check from the loop. Converting to a plain dict at the end hides that detail from callers, and sorting both levels makes the output predictable.
