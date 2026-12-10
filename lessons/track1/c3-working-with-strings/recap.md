# Recap: Working with strings

## Summary

- Strings are sequences, so indexing, slicing, in, len, + and * all work on them, but they cannot be changed in place.
- f-strings are the modern way to put values into text; format() and the % style do the same job in older code.
- Format specifications control width, alignment, decimals, padding, signs, separators and percentages.
- String methods such as split, join, find, replace and lower return new strings and leave the original alone.
- strip cleans up user input, the is-methods test what a string contains, and maketrans with translate swaps characters.

## Functions

| Call | What it does |
| --- | --- |
| f"...{value:spec}..." | Builds a string with values and optional format specifications. |
| str.format(*values) | Fills {} slots in a template string. |
| str.center(width, fill) | Centres the string in a field of the given width. |
| str.find(sub) | Returns the position of sub, or -1 if it is not found. |
| sep.join(seq) | Joins a sequence of strings with sep between them. |
| str.split(sep) | Splits the string into a list, on spaces by default. |
| str.lower(), str.upper(), str.title() | Return lowercase, uppercase or title-case copies. |
| str.replace(old, new) | Returns a copy with every old replaced by new. |
| str.strip(chars) | Removes spaces or the given characters from both ends. |
| str.startswith(prefix), str.endswith(suffix) | Check how a string begins or ends. |
| str.isdigit(), str.isalpha() | Check whether every character is a digit or a letter. |
| str.maketrans(from, to) | Builds a translation table of character swaps. |
| str.translate(table) | Applies a translation table to a string. |

## Next

Chapter 4 introduces dictionaries, which let you look values up by a name such as a person or a product instead of a position.
