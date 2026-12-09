# Examples for A3.1

## Worked example: pathlib and a with block

Iterating over an open file gives one line at a time, newline included, so large files never sit in memory. The with block closes the file even if the loop raises.

## Example 1: Taking paths apart and searching

`/` builds paths that work on every operating system. `rglob` searched all subfolders, and `relative_to` gives tidy paths for display. `mkdir(parents=True, exist_ok=True)` creates the whole chain and does not complain if it already exists.

## Example 2: Streaming a large file line by line

The loop holds one line at a time, so it would handle a file of any size. After the `with` block the file is closed automatically. The last part writes text in one encoding and reads it in another, which fails: always know (and state) the encoding.
