# Install Python and meet the interpreter

Install Python 3, open the interactive interpreter (the >>> prompt) and IDLE, and use it as a calculator. Learn how to quit and how to read a simple error message.

## Idea

Python is a program that reads instructions written in the Python language and carries them out. You can talk to it in two ways. The first is the **interactive interpreter**: you type one line at the `>>>` prompt, press Enter, and Python answers straight away. The second is a **saved program**: a file of instructions that Python runs from top to bottom. This lesson is about the first way, because it gives you instant feedback while you learn.

Think of the interpreter as a calculator that also understands words. Type `2 + 3` and it shows `5`. Type `"hi" * 3` and it shows `'hihihi'`. Whatever you type is an **expression**, and the interpreter shows you its value. That habit of trying something and looking at the answer is the fastest way to learn a language.

IDLE is the small editor that comes with Python. Its Shell window is the same interactive interpreter, with colours and a menu. In this course the editor in each exercise plays the role of a saved program, so there you need `print()` to see a result.

## How

- Install Python 3 from python.org (on Windows, tick "Add python.exe to PATH" in the installer). macOS and Linux often have it already: try `python3 --version` in a terminal.
- Start the interpreter by typing `python` (Windows) or `python3` (macOS, Linux) in a terminal, or open IDLE. The `>>>` prompt means Python is waiting for you.
- Type an expression and press Enter: Python works it out and shows the value on the next line.
- `print(...)` shows text without the quotes. At the prompt you rarely need it; in a saved program you always do.
- Leave with `exit()` or `quit()`, or press Ctrl+D (macOS, Linux) or Ctrl+Z then Enter (Windows).
- When something goes wrong Python prints an error. Read the **last line** first: it names the kind of error and what it was about.

## Common mistakes

**Typing a shell command at the `>>>` prompt.** `python hello.py` is something you type in the terminal, not inside Python. At `>>>` it gives a SyntaxError. Leave the interpreter first with `exit()`.

**Forgetting the brackets on print.** `print "hi"` was Python 2. In Python 3 it is `print("hi")`.

**Panicking at a long error.** Start at the bottom line, which says what went wrong, then look up to the line number that says where.

**Expecting a value to appear in a saved program.** In a file, a line like `2 + 3` is worked out and thrown away. Use `print(2 + 3)`.

## Key points

- The `>>>` prompt shows the value of every expression you type; a saved program shows only what you `print`.
- `print` can show several values separated by commas, with a space between them.
- Read errors from the bottom up: the last line names the error.
- Quit the interpreter with `exit()` or Ctrl+D / Ctrl+Z.
