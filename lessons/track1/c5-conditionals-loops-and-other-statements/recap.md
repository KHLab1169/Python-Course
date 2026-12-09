# Recap: Conditionals, loops and other statements

## Summary

- print takes several values plus sep and end, and import ... as renames what you import.
- Sequence unpacking, chained assignment and += make assignments shorter.
- Indented blocks belong to if, elif and else; values like 0, '' and [] count as false.
- Comparisons can be chained, and and and or stop as soon as the answer is known.
- while repeats while a condition holds; for walks through any sequence, with range for numbers.
- zip, enumerate, break, continue and loop else cover the common loop patterns, and comprehensions build lists, sets and dictionaries in one expression.

## Functions

| Call | What it does |
| --- | --- |
| print(*values, sep=' ', end='\n') | Prints values with sep between them and end after them. |
| import module as name | Imports a module under another name. |
| from module import name as other | Imports one name from a module, optionally renamed. |
| if / elif / else | Runs the first block whose condition is true. |
| x if condition else y | An expression that picks one of two values. |
| assert condition, message | Stops with AssertionError if the condition is false. |
| while condition: | Repeats a block while the condition is true. |
| for name in sequence: | Runs a block once for each item. |
| range(start, stop, step) | A sequence of whole numbers up to, not including, stop. |
| zip(seq1, seq2, ...) | Pairs up items from several sequences. |
| enumerate(seq, start=0) | Gives (count, item) pairs. |
| sorted(seq), reversed(seq) | A sorted list, and an iterator going backwards. |
| break, continue | Leave the loop, or skip to its next pass. |
| pass | Does nothing; a placeholder where a statement is required. |
| del name | Removes a name (or a list item or dictionary key). |
| eval(text), exec(text) | Run a string as an expression or as statements. Never use them on untrusted text. |

## Next

Chapter 6 shows how to wrap code in functions, so you can give a piece of work a name and reuse it.
