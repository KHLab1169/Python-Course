# Examples for A3.2

## Worked example: Round-tripping JSON and CSV

JSON keeps numbers and booleans as types, but CSV gives back every value as a string, so you convert columns yourself. When opening real CSV files, pass newline='' to open() so the csv module controls line endings.

## Example 1: JSON with types it does not know

`json.dumps` refuses dates, Decimals and sets; the `default` function converts them. Loading gives back plain strings and lists, so the reader must convert them again if it needs real dates. A trailing comma is invalid JSON, and the error says exactly where.

## Example 2: Reading a messy CSV without crashing

The quoted fields with commas and doubled quotes came through intact, something `split(",")` would break. Two bad rows were reported with line numbers while the good rows carried on. `DictWriter` quotes fields that need it when writing back out.
