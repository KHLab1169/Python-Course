# sys and os

Command-line arguments, the module path and exiting with sys; environment variables, paths and folders with os.

## Idea

Two modules connect your program to the world around it. **sys** is about the Python program itself: `sys.argv` holds the words typed after the script name on the command line, `sys.path` is the module search list, `sys.version_info` tells you which Python is running, and `sys.exit()` ends the program, optionally with a status code that other programs (and scripts) can check.

**os** is about the operating system: environment variables (`os.environ`), the current folder (`os.getcwd()`), listing and creating folders, and building file paths. Paths differ between systems (`\` on Windows, `/` elsewhere), so never glue them together by hand. Use `os.path.join`, or better, the newer `pathlib` module, whose `Path` objects join with `/` and work everywhere.

Command-line arguments always arrive as **strings**, even when they look like numbers, so convert them. For anything beyond one or two arguments, the `argparse` module (lesson 10.7) checks them and writes help text for you.

## How

- `sys.argv[0]` is the script name; `sys.argv[1:]` are the arguments, all strings.
- `sys.exit(0)` means success; `sys.exit(1)` or `sys.exit("message")` signals an error.
- `sys.version_info >= (3, 10)` checks the Python version.
- `os.environ.get("NAME", default)` reads an environment variable safely.
- `os.getcwd()` is the folder you started from, not necessarily where the script lives; `Path(__file__).parent` is the script's own folder.
- `pathlib.Path`: `Path("data") / "file.txt"`, `.exists()`, `.mkdir()`, `.iterdir()`, `.suffix`, `.stem`.

## Common mistakes

**Treating arguments as numbers.** `sys.argv[1] + 1` raises a TypeError. Convert first: `int(sys.argv[1])`.

**Building paths with `+ "/" +`.** It breaks on Windows. Use `Path(a) / b` or `os.path.join`.

**Assuming the current folder is the script's folder.** Starting the program from elsewhere changes `os.getcwd()`. Use `Path(__file__).parent` to find files next to your script.

**`os.environ["NAME"]` for an optional variable.** It raises a KeyError if missing. Use `.get` with a default.

## Key points

- `sys.argv` holds command-line arguments as strings; `sys.exit` ends the program with a status.
- `os.environ.get` reads environment variables safely.
- Use `pathlib.Path` (or `os.path.join`) to build paths that work on every system.
- The current folder and the script's folder are not the same thing.
