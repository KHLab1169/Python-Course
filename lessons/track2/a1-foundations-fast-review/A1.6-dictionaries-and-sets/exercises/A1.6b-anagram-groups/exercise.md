# Anagram groups

Group a word list into anagram sets with a dict keyed by sorted letters. Print groups with more than one word.

## Hints

- Two words are anagrams when they contain the same letters, so their sorted letters are equal.
- Use "".join(sorted(word.lower())) as the dict key and a list of words as the value.
- setdefault(key, []).append(word) builds the groups; afterwards keep only the lists longer than one.

## Explanation

Sorting the letters gives every anagram the same signature, which makes it a natural dict key. Lowercasing first means 'Tinsel' joins the 'listen' group. This is one pass over the words, far faster than comparing every pair.
