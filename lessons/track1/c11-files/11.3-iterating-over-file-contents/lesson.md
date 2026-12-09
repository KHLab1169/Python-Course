# Iterating over file contents

Looping over a file character by character, line by line, all at once, and lazily with the file as an iterator.

## Idea

There are several ways to walk through a file, and the right one depends on its size. For small files, reading everything at once with `read()` or `readlines()` is simple. For any file that might be large (logs, data exports), loop over the file object directly: `for line in f:`. A file object is an **iterator** that hands out one line at a time, so only the current line is held in memory. A 10 GB log file can be processed on a laptop this way.

When you need finer control, `read(n)` reads a fixed number of characters or bytes, which is how binary formats and very long single-line files are processed in **chunks**. A `while True:` loop that breaks when `read` returns an empty string handles that.

Line-by-line processing combines naturally with everything you have learned: `strip()` to clean, `split()` to separate fields, `Counter` to count, generators to build pipelines. A program that reads a file, transforms each line and writes another file is one of the most common real-world Python scripts.

## How

- `for line in f:` reads lazily, one line at a time; this is the default choice.
- `f.read()` and `f.readlines()` load everything: fine for small files only.
- `f.read(n)` in a `while True:` loop reads chunks; stop when it returns `""` (or `b""` in binary mode).
- `enumerate(f, start=1)` gives line numbers.
- Strip each line before using it; skip blank lines with `if not line.strip(): continue`.
- A generator function that yields cleaned lines makes file processing reusable.

## Common mistakes

**Calling `read()` on a huge file.** It loads everything into memory. Loop over the file instead.

**Looping over the same file object twice.** The second loop gets nothing, because the position is at the end. Reopen the file, or call `f.seek(0)`.

**Forgetting the end condition in a chunk loop.** Without `if not block: break` the loop never ends.

**Mixing `readline()` and `for line in f` carelessly.** Both move the same position; use one style per pass.

## Key points

- `for line in f:` reads lazily and works for files of any size.
- `read()` and `readlines()` are only for small files.
- `read(n)` in a loop processes data in chunks; an empty result means the end.
- Combine line loops with strip, split, Counter and generators for real processing jobs.
