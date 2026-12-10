# Line counter

Count lines, words and characters of a file like wc, using pathlib and a with block.

## Hints

- Open the file once and loop over it line by line, keeping three running totals.
- len(line) counts characters including the newline; len(line.split()) counts words separated by any whitespace.
- Use Path(path).open(encoding='utf-8') inside a with block and return the three totals as a tuple.

## Explanation

One pass over the file updates all three counts, so memory use stays flat no matter how big the file is. str.split() with no argument splits on any run of whitespace and ignores blank lines. The real wc -c counts bytes, not characters, so the two differ on accented text; use len(line.encode()) if you want bytes.
