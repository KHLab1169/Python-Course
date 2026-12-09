# Practice: Append and count lines

Write append_line(path, text) and count_lines(path).

Specification:
- append_line adds text and a newline to the end of the file, creating it if needed, using UTF-8.
- count_lines returns the number of lines in the file, or 0 if the file does not exist.

Examples:
- after append_line("log.txt", "one") and append_line("log.txt", "two"), count_lines("log.txt") is 2 and the file contains one\ntwo\n

Edge cases: count_lines("missing.txt") is 0; appending never erases earlier lines.

## Hints

- Mode "a" appends and creates the file if needed; mode "w" would erase it.
- Write text + "\n" so each call adds one line.
- Read the whole file with read() and count the newline characters with count("\n"). Catch FileNotFoundError and return 0.

## Explanation

The file mode decides everything here: "a" keeps what is there, "w" empties the file first. Closing each file when you are done makes sure the text is really written; the next lesson shows with, which closes it for you.
