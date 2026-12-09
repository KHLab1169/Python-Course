# Files, paths and context managers

open(), with blocks, pathlib, encodings and reading large files line by line.

## Idea

Reading and writing files always follows the same shape: open, use, close. The `with` statement makes the closing automatic: `with open(path) as f:` closes the file when the block ends, even if an exception is raised inside it. That object is a **context manager**, and the pattern works the same for locks, network connections and database transactions.

Text files have an **encoding**: the rule for turning characters into bytes. Use UTF-8 explicitly (`encoding="utf-8"`): the default depends on the operating system, and code that works on your Mac can fail on a Windows machine with a UnicodeDecodeError. Binary files (images, archives) are opened with `"rb"`/`"wb"` and give `bytes`.

`pathlib.Path` is the modern way to handle paths: `/` joins parts, `.name`, `.stem`, `.suffix` and `.parent` take paths apart, `.exists()`, `.is_file()` and `.glob("*.csv")` query the disk, and `read_text`/`write_text` handle small files in one call. For big files, **iterate over the file object**: `for line in f:` reads one line at a time, so a 10 GB log uses almost no memory, whereas `f.read()` or `readlines()` load everything at once.

## How

- `with open(path, encoding="utf-8") as f:`; modes `"r"`, `"w"` (truncate), `"a"` (append), `"x"` (create, fail if exists), add `"b"` for bytes.
- `Path(...) / "sub" / "file.txt"`; `.name`, `.stem`, `.suffix`, `.parent`, `.with_suffix(".bak")`.
- `path.read_text(encoding="utf-8")` / `write_text(...)` for small files.
- `for line in f:` for large files; `line.rstrip("\n")` removes the newline.
- `path.glob("*.log")`, `rglob("*.py")` for recursive search; `mkdir(parents=True, exist_ok=True)`.
- `newline=""` when opening CSV files (next lesson).

## Common mistakes

**Opening files without `with`.** An exception leaves them open. Always use a `with` block.

**Omitting `encoding=`.** The default differs between systems. Say `encoding="utf-8"`.

**`f.read()` on huge files.** It loads everything into memory. Iterate over the lines.

## Key points

- `with open(...)` closes files automatically, even on errors.
- State the encoding; UTF-8 is the safe default.
- `pathlib.Path` joins, splits and searches paths portably.
- Iterate over a file to process large data line by line.
