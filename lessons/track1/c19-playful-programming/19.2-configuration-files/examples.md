# Examples for 19.2

## Worked example: Reading settings with configparser

A configuration file lets people change how a program behaves without touching the code. Everything is read as text; getint and getboolean convert it for you.

## Example 1: Defaults first, file second

The file overrode `minutes`, `sound` and `title`; `volume` and `width` kept their defaults. The missing file is silently skipped, which is why `read` returns the list of files it actually found. `fallback` covers a key that exists nowhere.

## Example 2: Validating settings with clear messages

A typo in the file produces a clear message naming the bad value, and an out-of-range number is caught before it causes strange behaviour later. `read_string` is used here so the example needs no file; with a file it would be `config.read(path)`.
