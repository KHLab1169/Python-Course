# Command-line tools with argparse

Arguments, flags, subcommands, exit codes and help text people can use.

## Idea

A command-line tool is often the most useful form a Python program can take: it runs on servers, in scripts and in CI, and composes with other tools. `argparse` turns `sys.argv` into a tidy namespace object and handles the boring, error-prone parts: types, defaults, required values, help text and error messages.

You declare what the program accepts. **Positional** arguments are required and identified by position (`logtool access.log`). **Options** start with dashes and have names (`--level ERROR`, short form `-l`). **Flags** are options without values (`--verbose`, with `action="store_true"`). `type=int` converts and validates, `choices=[...]` limits values, `nargs="+"` accepts several. Larger tools use **subcommands**, like `git commit` and `git push`, each with its own arguments, via `add_subparsers`.

Well-behaved tools follow conventions: `--help` explains everything (argparse generates it), errors go to **stderr**, and the **exit code** tells the caller what happened: 0 for success, non-zero for failure (argparse itself exits with 2 for bad usage). Structure the program as `main(argv=None)` returning an exit code, so tests can call it with a list of arguments.

## How

- `parser = argparse.ArgumentParser(prog=..., description=...)`.
- `add_argument("path")` positional; `add_argument("-n", "--count", type=int, default=10)`; `add_argument("--verbose", action="store_true")`.
- `choices=[...]`, `nargs="+"`, `required=True`, `help="..."`, `metavar="N"`.
- Subcommands: `sub = parser.add_subparsers(dest="command", required=True)`; `sub.add_parser("stats")`.
- `def main(argv=None): args = parser.parse_args(argv)`; finish with `sys.exit(main())`.
- Print errors to `sys.stderr`; return 0 on success, 1 for failure.

## Common mistakes

**Parsing `sys.argv` by hand.** You will reinvent help, errors and type checks badly.

**Calling `parse_args()` at import time.** Tests cannot pass arguments. Put it in `main(argv=None)`.

**Exiting with 0 on failure.** Scripts and CI then think everything worked. Return non-zero.

## Key points

- argparse declares positionals, options and flags, with types and choices.
- Subcommands structure larger tools.
- `--help` and error messages come for free.
- `main(argv=None)` returning an exit code makes the tool testable.
