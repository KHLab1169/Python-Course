# Examples for A7B.2

## Worked example: bool() is not a parser

bool() only asks whether a string is empty, so "false" and "0" both became True. The explicit parser accepted only the spellings it knows and refused the rest with a clear message.

## Example 1: Parsing environment-style settings into a dataclass

Every value arrived as text. The parser converted each one according to its field, used the default for the missing key, and reported the typo "timout" as an unknown key instead of silently ignoring it.

## Example 2: Paths in nested errors

Each item was parsed with its own path prefix, so the problems point at the exact item and field, and all of them were reported together.
