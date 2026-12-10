# Opening, reading and writing files

open, file modes (r, w, a, b, +), read, write, and text versus binary.

## Idea

Variables vanish when a program ends; **files** keep data between runs. `open(name, mode)` connects your program to a file and returns a **file object** you read from or write to. The **mode** says what you intend to do: `"r"` reads (the default), `"w"` writes and **empties the file first**, `"a"` appends to the end, and `"x"` creates a new file but refuses if one already exists. Adding `"+"` allows reading and writing together.

Files come in two flavours. **Text mode** (the default) gives and takes strings, translating bytes into characters with an **encoding**. Use `encoding="utf-8"` so accents and emoji work the same on every computer; without it, Windows may use a different default. **Binary mode** (add `"b"`, as in `"rb"`) gives raw `bytes`, which is what images, audio, ZIP files and anything that is not text need.

`read()` returns the whole file, `read(n)` the next n characters, and `write(text)` adds text and returns how many characters were written. `write` does not add a newline for you. When you are done, the file must be closed so everything is written to disk; the next lesson shows how `with` does that automatically.

## How

- `open(path, "r", encoding="utf-8")` to read text; `"w"` to overwrite; `"a"` to add; `"x"` to create only if new.
- `"rb"` and `"wb"` for binary data; you then read and write `bytes`, not `str`.
- `f.read()`, `f.read(n)`, `f.write(text)`; add `"\n"` yourself when you want line breaks.
- Opening a missing file for reading raises FileNotFoundError.
- `"w"` destroys the old contents the moment the file is opened.
- `pathlib.Path(p).read_text()` and `.write_text()` are one-line shortcuts for small files.

## Common mistakes

**Opening with `"w"` when you meant `"a"`.** All earlier content is lost immediately. Use `"a"` to add.

**Leaving out the encoding.** A file written on one computer may show garbled accents on another. Pass `encoding="utf-8"`.

**Writing numbers directly.** `f.write(42)` raises a TypeError. Convert: `f.write(f"{42}\n")`.

**Opening binary files in text mode.** Images and ZIP files get corrupted or raise decode errors. Use `"rb"` and `"wb"`.

## Key points

- `open(path, mode, encoding="utf-8")` returns a file object; the mode says read, write, append or create.
- `"w"` empties the file as soon as it opens; `"a"` adds to the end.
- Text mode works with `str`; binary mode (`"b"`) works with `bytes`.
- `write` adds exactly what you give it, newlines included only if you add them.
