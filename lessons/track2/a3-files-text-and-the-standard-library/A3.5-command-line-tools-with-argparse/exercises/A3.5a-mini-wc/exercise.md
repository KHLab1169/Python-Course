# Mini wc

Add -l, -w and -c flags and several file arguments, with sensible --help text.

## Hints

- Add -l, -w and -c as store_true flags and a files positional with nargs='+'.
- If none of the three flags is given, behave like wc and show all of them.
- Write main(argv=None) that returns an exit code, print errors to sys.stderr, and add a total row when there is more than one file.

## Explanation

Keeping parsing in build_parser and logic in main(argv) means you can test the tool by calling main with a list instead of spawning a process. Returning an exit code and passing it to sys.exit tells scripts and CI whether it worked. Error messages go to stderr so they never mix into output that someone pipes into another command.
