# Hello, with arguments

Write greet.py that reads a name from sys.argv and prints a formatted greeting. Print a usage message when the argument is missing.

## Hints

- Command-line arguments arrive as a list of strings in sys.argv after you import sys.
- sys.argv[0] is the script's own name, so the first real argument is sys.argv[1]. Check len(sys.argv) before indexing it.
- Print the usage line and call sys.exit(1) when there are fewer than 2 items; join sys.argv[1:] with spaces so 'Ada Lovelace' works too.

## Explanation

sys.argv holds the script name followed by every argument as a string. Checking the length first avoids an IndexError when no name is given. Joining sys.argv[1:] handles names with spaces, which the shell splits into separate arguments.
