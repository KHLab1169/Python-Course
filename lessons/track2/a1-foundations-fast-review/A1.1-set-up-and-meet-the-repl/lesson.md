# Set up and meet the REPL

Install Python 3.12 or newer, run code from the REPL, a script file and your editor. Learn what the interpreter does and how to read a traceback.

## Idea

Python code runs in an **interpreter**: a program that reads your source, compiles it to bytecode and executes it line by line. You can talk to it in three ways. The **REPL** (type `python` and get a `>>>` prompt) evaluates each line as you type it, which is ideal for trying an idea in seconds. A **script** (`python app.py`) runs a whole file from top to bottom. An **editor** such as VS Code or PyCharm runs scripts for you and adds highlighting, completion and a debugger. Professionals use all three: the REPL to explore, files for anything worth keeping.

Install Python 3.12 or newer from python.org (or your system's package manager) and check with `python --version` (`py --version` on Windows). Arguments typed after the script name arrive in `sys.argv`, a list whose first item is the script name itself.

When something goes wrong, Python prints a **traceback**. Read it from the bottom up: the last line names the exception and its message, and the lines above show the chain of calls that led there, ending at the exact line that failed. Most beginner time is lost by reading tracebacks from the top.

## How

- `python` opens the REPL; `exit()` or Ctrl+D (Ctrl+Z, Enter on Windows) leaves it.
- In the REPL, a bare expression shows its value; in a script, only `print` shows anything.
- `python script.py arg1 arg2` → `sys.argv == ["script.py", "arg1", "arg2"]`.
- `_` in the REPL holds the last result; `help(x)` and `dir(x)` explore objects.
- Read tracebacks bottom-up: exception type, message, then the failing line.
- `python -i script.py` runs a script and then leaves you in the REPL with its variables.

## Common mistakes

**Reading the traceback from the top.** The cause is on the last line, and the failing line just above it.

**Expecting a script to show values like the REPL does.** Scripts need `print`.

**Several Pythons installed, and `pip` installing into the wrong one.** Use `python -m pip` so pip matches the interpreter.

## Key points

- REPL to explore, scripts to keep, editor to work comfortably.
- `sys.argv` holds the script name and its arguments.
- Return non-zero exit codes and print usage to stderr on bad input.
- Read tracebacks bottom-up.
