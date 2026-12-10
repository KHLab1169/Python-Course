# String methods, part 2

strip and its cousins, translate with maketrans, startswith and endswith, and the is-methods like isdigit and isalpha.

## Idea

Text that comes from users, files or the web is rarely clean. It has stray spaces, inconsistent capitals, unexpected characters and values that should be numbers but might not be. The methods in this lesson are the toolkit for **cleaning** text and **checking** what kind of text you have before you use it.

`strip()` removes whitespace (spaces, tabs, newlines) from both ends; `lstrip()` and `rstrip()` do one side only. Given an argument, they remove any of those characters from the ends instead. Lines read from a file end with `\n`, so `line.strip()` is one of the most common calls in Python. `startswith` and `endswith` check how text begins or ends, and accept a tuple of options.

The **is-methods** answer questions about the characters: `isdigit()` (only digits), `isalpha()` (only letters), `isalnum()` (letters or digits), `isspace()`, `isupper()` and `islower()`. They return `True` or `False`, which makes them ideal for checking input before converting it. For swapping or deleting many characters at once, `str.maketrans` and `translate` are faster and tidier than a chain of `replace` calls.

## How

- `strip()`, `lstrip()`, `rstrip()` remove whitespace; `strip("*-")` removes any of those characters from the ends.
- `startswith(prefix)` and `endswith(suffix)`; pass a tuple to accept several: `name.endswith((".jpg", ".png"))`.
- `isdigit()`, `isalpha()`, `isalnum()`, `isspace()`, `isupper()`, `islower()` return `True` or `False`. An empty string gives `False`.
- `str.maketrans("abc", "xyz")` pairs characters by position; a third argument lists characters to delete. Use it with `text.translate(table)`.
- `removeprefix` and `removesuffix` (Python 3.9+) remove one exact piece from the start or end.

## Common mistakes

**Thinking `strip("abc")` removes the word "abc".** It removes any of the characters a, b and c from the ends. Use `removeprefix` or `removesuffix` for an exact piece.

**Using `isdigit` to check for any number.** Negative numbers and decimals fail it. Try the conversion inside `try`/`except ValueError` instead (chapter 8).

**Forgetting the newline at the end of lines from a file.** `line == "done"` is false for `"done\n"`. Strip first.

**Passing a list to `endswith`.** It must be a tuple: `endswith((".a", ".b"))`.

## Key points

- `strip` and its cousins clean the ends of text; with an argument they remove those characters.
- `startswith` and `endswith` accept a tuple of options.
- The is-methods check what kind of characters a string holds; empty strings give `False`.
- `maketrans` plus `translate` swap or delete many characters in one go.
