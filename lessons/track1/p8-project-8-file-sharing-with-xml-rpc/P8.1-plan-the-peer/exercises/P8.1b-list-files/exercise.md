# List files

Expose a function that returns the file names in a shared folder.

## Hints

- Pick one folder to share and make sure it exists with mkdir(exist_ok=True).
- Path.iterdir() gives everything in a folder. Keep only entries where is_file() is true and take their .name.
- Return a sorted list: XML-RPC can send lists of strings back to the client without any extra work.

## Explanation

XML-RPC can carry numbers, strings, lists, dictionaries and a few other types, so a list of file names goes across unchanged. Skipping folders with is_file() keeps the answer honest about what can actually be fetched. A common mistake is returning Path objects, which XML-RPC cannot send; convert them to strings or names first.

## Checklist

- Expose a function that returns the file names in a shared folder
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
