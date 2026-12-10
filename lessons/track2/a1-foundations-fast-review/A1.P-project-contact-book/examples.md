# Examples for A1.P

## Worked example: A dict of dicts

The outer dict maps a name to an inner dict of fields, and two subscripts reach a single field. pop with a default removes a key without raising if it is missing.

## Example 1: The data layer, tested without any typing

Normalising the key caught the duplicate despite different spacing and capitals, and validation rejected a phone that is not a number. Using `error.args[0]` prints the message cleanly (a KeyError's `str` would add quotes). None of this needed the command loop.

## Example 2: Saving safely and a match-based command loop

`os.replace` swaps in the new file in one step, so a crash mid-save cannot corrupt the contacts. The loop is thin: it splits each line, matches the shape and stops at "quit" (the last "list" never runs). Loading again shows the data survived "restarting" the program.
