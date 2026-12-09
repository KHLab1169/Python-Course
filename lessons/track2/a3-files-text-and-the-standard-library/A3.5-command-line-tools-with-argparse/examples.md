# Examples for A3.5

## Worked example: Positionals, options and flags

Passing a list to parse_args lets you try a parser without a terminal; with no argument it reads sys.argv. type= converts text for you and choices= rejects anything else with a clear message.

## Example 1: Subcommands and a testable main

Because `main` takes a list, it can be called directly in tests instead of from a shell. Bad input produces argparse's usage line and a specific error message, then exit code 2. The stderr redirect only exists so the errors appear on this page.

## Example 2: The help text you get for free

argparse writes the usage line and the full help from your declarations, including defaults and choices. The parsed result is a namespace with one attribute per argument, already converted to the right types.
