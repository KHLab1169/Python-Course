# String methods, part 1

center, find, join, split, lower, upper, title and replace.

## Idea

String **methods** are functions that belong to every string and work on it: `"hello".upper()`. A handful of them do most of the everyday work of cleaning, searching and reshaping text, and learning them well saves you from writing fiddly loops.

The most important pair is **split** and **join**. `split` breaks a string into a list of pieces: with no argument it splits on any run of spaces, tabs or newlines; with an argument it splits on exactly that text. `join` is the opposite: it is called **on the separator** and glues a list of strings together, as in `", ".join(names)`. Reading CSV-like lines, cleaning user input and building sentences all come down to these two.

Remember that strings are immutable, so every method here returns a **new** string (or a list or number) and leaves the original alone. That also means you can chain calls: `text.strip().lower().replace("-", " ")` runs left to right, each step working on the result of the previous one.

## How

- `split()` splits on whitespace and drops empty pieces; `split(",")` splits on each comma exactly.
- `sep.join(list_of_strings)` joins with `sep` between items. All items must be strings.
- `lower()`, `upper()`, `title()`, `capitalize()` change case.
- `replace(old, new)` replaces every occurrence; `replace(old, new, 1)` only the first.
- `find(sub)` gives the first position or `-1`; `index(sub)` is the same but raises a ValueError when missing; `count(sub)` counts.
- `center(width, fill)` centres text in a given width.

## Common mistakes

**Calling join on the list.** `names.join(", ")` fails. The separator does the joining: `", ".join(names)`.

**Joining numbers.** `", ".join([1, 2])` raises a TypeError. Convert first: `", ".join(str(n) for n in nums)`.

**Using `split(" ")` on messy spacing.** Double spaces produce empty strings in the list. Plain `split()` handles any amount of whitespace.

**Testing `find` like a boolean.** `if text.find("x"):` is wrong because position 0 counts as false and -1 as true. Use `if "x" in text:`.

## Key points

- `split` turns text into a list; `sep.join(list)` turns a list back into text.
- Case methods, `replace`, `find`, `index` and `count` cover most searching and cleaning.
- Every method returns a new value; chain them or assign the result.
- Use `in` for yes/no questions, `find` when you need the position.
