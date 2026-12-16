# Package it

Make the log analyzer an installable package with a console command.

Call the command logtool, put the parsing and summarising in parser.py and the command line in cli.py. Log lines look like this: 2026-10-31 12:00:05 ERROR db: timeout

## Hints

- Move the analyzer from 3.P into src/logtool/ and split it: parsing and summarising in parser.py, argparse in cli.py.
- Add [project.scripts] logtool = 'logtool.cli:main' and install with pip install -e .
- Have the CLI read the file lazily by passing the open file object to the summary function.

## Explanation

parser.py has no argparse or printing, so it can be imported and tested on its own, and cli.py only translates between the shell and those functions. Passing the open file to summarize keeps memory flat for big logs, because a file object yields one line at a time. Returning an exit code from main lets scripts detect failures such as a missing file.

## Checklist

- Make the log analyzer an installable package with a console command
- After pip install -e ., logtool runs as a command from any folder
- parser.py has no argparse and no printing, so it can be imported and tested alone
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
