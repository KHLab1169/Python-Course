# Todo subcommands

Build todo.py with add, list and done subcommands, storing data in a JSON file.

## Hints

- parser.add_subparsers(dest='command', required=True) gives you add, list and done sub-parsers.
- Store the list as JSON: a list of {'text': ..., 'done': false} objects. Load it at the start of every command and save after changes.
- Give done a type=int positional and check that the number is in range before marking it.

## Explanation

Subparsers give each command its own arguments and help text, and dest='command' tells you which one ran. The file is the single source of truth: load, change, save, so nothing is lost between runs. Users count from 1 and lists from 0, which is why the code converts with number - 1 and checks the range first.
