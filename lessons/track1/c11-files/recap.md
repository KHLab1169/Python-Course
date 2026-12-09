# Recap: Files

## Summary

- open(name, mode) gives you a file object; the mode says read, write, append, text or binary.
- write adds exactly what you give it, so add \n yourself at the end of each line.
- The with statement closes files for you, even when something goes wrong.
- readline, readlines and read give you one line, a list of lines, or everything.
- Looping over a file object reads one line at a time and works for files of any size.

## Functions

| Call | What it does |
| --- | --- |
| open(name, mode) | Opens a file and returns a file object. |
| modes r, w, a, b, + | Read, write (empties the file), append, binary, read and write. |
| file.read([size]) | Reads everything, or up to size characters or bytes. |
| file.readline() | Reads one line, including its newline. |
| file.readlines() | Reads all remaining lines into a list. |
| file.write(text) | Writes a string (or bytes in binary mode). |
| file.writelines(lines) | Writes each string in a list, without adding newlines. |
| file.close() | Closes the file and saves what was written. |
| with open(...) as f: | Opens a file and closes it automatically at the end of the block. |
| for line in file: | Reads the file lazily, one line per loop. |
| os.path.getsize(name) | The size of a file in bytes. |
| pathlib.Path(name).read_text() / write_text() | Reads or writes a whole text file in one call. |

## Next

Your programs have talked to the user through the terminal so far; the next chapter gives them windows, buttons and text boxes.
