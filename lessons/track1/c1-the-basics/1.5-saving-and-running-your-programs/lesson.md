# Saving and running your programs

Writing programs in a file, running them from IDLE and from the command line, adding comments, and keeping the window open long enough to see the result.

## Idea

Typing at the `>>>` prompt is great for experiments, but everything disappears when you close the window. Real programs live in **files** ending in `.py`. When you run one, Python starts at the top line and carries out each statement in order, then stops. Nothing is shown unless the program calls `print` (or writes to a file).

You can run a file in several ways. In IDLE, open it and press F5. In a terminal, go to the folder with `cd` and type `python name.py` (`python3 name.py` on macOS and Linux). Editors like VS Code have a Run button that does the same thing. In this course, the editor in each exercise works like a small file: Run executes it from top to bottom.

**Comments** start with `#` and run to the end of the line. Python ignores them; they are notes for people, including you in three months. Good comments say **why** something is done, not what the code already says.

## How

- Save your code as a `.py` file in a folder you can find again, such as `Documents/python`.
- In a terminal: `cd` into that folder, then `python file.py` (Windows) or `python3 file.py`. The output appears in the terminal.
- A program runs top to bottom; a line can only use names created by lines above it.
- `#` starts a comment. Use a short comment at the top to say what the file does.
- Double-clicking a `.py` file on Windows opens a window that closes as soon as the program ends. Run it from a terminal instead, or put `input("Press Enter to finish")` at the end.
- On macOS and Linux a first line like `#!/usr/bin/env python3` lets you run the file directly after `chmod +x file.py`.

## Common mistakes

**Saving with the wrong extension.** `hello.py.txt` (Windows can hide the `.txt`) will not run as Python. Check the full file name.

**Running from the wrong folder.** "No such file or directory" usually means the terminal is in another folder. Use `cd` to get to the file first, or give its full path.

**Expecting values to show without print.** A file that only says `2 + 3` runs silently. Use `print(2 + 3)`.

**Comments that repeat the code.** `x = x + 1  # add 1 to x` adds nothing. Say why: `# one more attempt used`.

## Key points

- Programs live in `.py` files and run from top to bottom.
- Run a file with F5 in IDLE or `python file.py` in a terminal opened in the right folder.
- Only `print` (or writing a file) makes a program show anything.
- `#` starts a comment; use comments to explain why, not what.
