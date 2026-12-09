# Lines, closing and with

readline, readlines and writelines, closing files, and why the with statement is the right way.

## Idea

Most text files are read **line by line**. `readline()` returns the next line, including its `\n`, and an empty string at the end of the file. `readlines()` returns all lines as a list. `writelines(list)` writes each string exactly as given, without adding newlines. In practice the cleanest way to go through lines is to loop over the file itself (next lesson).

A file must be **closed** when you are finished. Closing writes any remaining buffered data to disk and frees the file for other programs. If a program crashes between `open` and `close`, the file may be left incomplete or locked. Calling `close()` yourself in a `finally` block works, but there is a better way.

The **with statement** closes the file automatically when the block ends, whether it ends normally, with `return`, or with an exception. `with open(path) as f:` is the standard way to work with files in Python, and you should use it every time. It is an example of a **context manager**, an object that sets something up at the start of a block and cleans up at the end; locks, database connections and temporary settings use the same idea.

## How

- `f.readline()` returns one line with its `\n`, or `""` at the end.
- `f.readlines()` returns a list of all lines (each with `\n`).
- `f.writelines(lines)` writes the strings as they are; include `"\n"` in each one.
- `with open(path) as f:` closes the file when the block ends, even after an error.
- Several files in one statement: `with open(a) as src, open(b, "w") as dst:`.
- `f.closed` tells you whether a file is closed; reading a closed file raises ValueError.

## Common mistakes

**Forgetting to close a file you wrote.** The last part may never reach the disk. Use `with`.

**Expecting `writelines` to add newlines.** It does not: `writelines(["a", "b"])` writes `ab`.

**Comparing lines without stripping.** `line == "done"` is false for `"done\n"`. Compare `line.strip()`.

**Using the file after the with block.** It is closed; reading raises a ValueError. Do the work inside the block or save the data to a variable.

## Key points

- `readline` and `readlines` keep the `\n`; `writelines` adds nothing.
- Closing a file finishes writing it and frees it.
- `with open(...) as f:` closes the file automatically, even after an error.
- Strip lines before comparing or converting them.
