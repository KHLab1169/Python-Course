# Examples for 19.1

## Worked example: A five-line prototype

It is rough: the text is typed into the code, capitals and punctuation would confuse it, and the output is plain. But it answers the question in a minute, and each improvement (read a file, ignore case, print a nice table) is now a small, separate step.

## Example 1: Version 1, a rough prototype

Six lines answer "which words are most common?", but the answer is muddled: "The" and "the" count separately and punctuation sticks to words ("cat!" and "dog,"). That is fine for a first try: it works, and it shows exactly what to fix next.

## Example 2: Version 3, after small improvements

Each improvement was one small step: lower-casing, then removing punctuation, then `Counter`, then functions with parameters, then a quick check. The result is easier to test and reuse, and every intermediate version worked.
