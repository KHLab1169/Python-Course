# Strings: a first look

Single and double quotes, escaping quotes, joining strings with +, str versus repr, long strings with triple quotes, raw strings for paths, and a short note on Unicode and bytes.

## Idea

A **string** is a piece of text: a sequence of characters between quotes. Single quotes `'hi'` and double quotes `"hi"` mean exactly the same thing. Having both is handy: use double quotes when the text contains an apostrophe (`"Let's go"`) and single quotes when it contains double quotes (`'She said "yes"'`).

Some characters cannot be typed directly inside quotes, so Python uses **escape sequences** starting with a backslash: `\n` is a new line, `\t` a tab, `\'` and `\"` a quote, and `\\` a real backslash. When you want the backslashes kept as they are (Windows paths, regular expressions), put an `r` in front to make a **raw string**: `r"C:\new\table"`.

There are two ways to show a value. `print` shows the text itself, the way a user should see it. The interpreter's echo (and the `repr()` function) shows the value the way you would type it in code, quotes and escapes included. That difference explains why `>>> "a\nb"` shows `'a\nb'` while `print("a\nb")` shows two lines.

`len(s)` counts the characters in a string: `len("hello")` is `5`, and spaces and punctuation count too, so `len("hi there!")` is `9`.

## How

- Quotes: `'...'` or `"..."`. Triple quotes `"""..."""` allow text over several lines.
- Join with `+` (`"Py" + "thon"`), repeat with `*` (`"ab" * 3`). Only strings can be joined to strings: use `str(42)` for a number.
- Escapes: `\n` new line, `\t` tab, `\\` backslash, `\'` and `\"` quotes.
- Raw strings `r"..."` keep backslashes as typed. (A raw string cannot end with a single backslash.)
- `str(x)` gives the friendly text; `repr(x)` gives the code-like text.
- Python 3 strings are Unicode, so `"café"` and emoji just work. `"café".encode("utf-8")` gives the **bytes** used to store or send it.

## Common mistakes

**Joining a number to text with `+`.** `"Age: " + 36` raises a TypeError. Use `"Age: " + str(36)` or `print("Age:", 36)`.

**Windows paths without `r`.** `"C:\new\test.txt"` hides a new line and a tab inside. Write `r"C:\new\test.txt"` or use forward slashes, which Windows also accepts.

**Mismatched quotes.** `'It's'` ends the string after `It`. Use `"It's"` or escape it: `'It\'s'`.

**Thinking the echo is the output.** Quotes in the interpreter's answer are not part of the text; `print` shows the real text.

## Key points

- Single and double quotes are the same; pick the one that avoids escaping.
- Backslash escapes: `\n`, `\t`, `\\`, `\'`, `\"`; `r"..."` keeps backslashes.
- `+` joins strings, `*` repeats them; convert numbers with `str()` first.
- `print` shows text for people; the echo and `repr()` show it as code.
