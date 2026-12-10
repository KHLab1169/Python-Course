# Examples for 10.3

## Worked example: Facts about the program and the computer

This output comes from running python example.py red green on Linux. On Windows os.sep is a backslash, which is why os.path.join is safer than typing slashes yourself.

## Example 1: Reading command-line arguments

The first line fakes the command line so the example runs here; in a real script `sys.argv` is filled in for you. Each argument is text until `float()` converts it. `sys.exit` with a message would print it and stop with an error status.

## Example 2: Paths and folders that work on every system

`Path` objects join with `/` and produce the right separator on each system. `glob("*.csv")` finds matching files, and `suffix`, `stem` and `parent` pick a path apart. `environ.get` with a default never fails, even when the variable is not set.
