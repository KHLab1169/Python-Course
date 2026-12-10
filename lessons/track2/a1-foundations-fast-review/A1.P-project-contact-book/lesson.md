# Project: contact book

Pull the module together in one program.

## Idea

The module project is a **contact book**: a command-line program to add, find, update, delete and list contacts, with the data saved between runs. It is small, but it exercises everything from this module: strings and formatting, conditionals and `match`, loops, dictionaries, functions and exceptions.

Plan the **data model** first. A dictionary keyed by a normalised name (lower case, trimmed) gives instant lookups and prevents duplicates like "Ada" and " ada ". Each value is a small dictionary of fields. Saving to **JSON** keeps the data human-readable and needs only the standard library.

Then separate the program into layers. **Pure functions** do the work on the data (`add_contact(book, name, phone)` returns or modifies the book and raises an exception on bad input). A thin **command loop** reads lines, dispatches with `match`, calls the functions and prints results or error messages. Storage functions load and save the file. This structure keeps each part small and testable: the functions can be checked without typing anything, and the loop has almost no logic of its own.

## How

- Key contacts by a normalised name: `name.strip().casefold()`; keep the display name as a field.
- Validate input in the data functions; raise ValueError or KeyError with clear messages.
- Command loop: read a line, `match line.split(maxsplit=1)`, call a function, catch the expected errors.
- Save with `json.dump(book, f, indent=2)`; load with a fallback to `{}` when the file is missing.
- Write to a temporary file and rename it, so a crash never leaves a half-written file.

## Common mistakes

**Keying by the raw name.** "Ada" and "ada " become two contacts. Normalise.

**Logic inside the input loop.** It cannot be tested. Put the work in functions.

**Writing the data file in place.** A crash halfway leaves it corrupt. Write a temporary file and replace.

## Key points

- Plan the data model: normalised keys, small dicts of fields, JSON storage.
- Pure data functions validate and raise; the command loop just dispatches.
- `match` keeps command parsing readable.
- Save atomically with a temporary file and `os.replace`.
