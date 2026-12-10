# Practice: Make a slug

Write a program that reads a title and prints a URL slug: the words in lower case, joined with single dashes.

Input: one line of text.

Output: the slug on one line.

Examples:
- input Hello Big World → output hello-big-world
- input Python  for   Everyone → output python-for-everyone

Edge cases: extra spaces, including at the ends, never produce empty pieces or double dashes.

## Hints

- split() with no argument splits on any run of spaces and ignores spaces at the ends.
- "-".join(words) puts a dash between the words.
- lower() can come before or after splitting.

## Explanation

split() without an argument is the robust choice: it never produces empty strings, unlike split(" ") or replace(), which turn double spaces into double dashes.
