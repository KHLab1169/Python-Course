# Examples for 11.2

## Worked example: Lines, lists of lines, and with

The with block closes the file as soon as the indented code finishes, even if an error happens inside it. That is why it is the normal way to work with files.

## Example 1: Reading lines and writing them back

`readline` takes one line and `readlines` the remaining ones, both keeping the `\n`. After the last line `readline` returns an empty string. `strip()` removes the newline characters when you only want the words.

## Example 2: with closes the file even when something goes wrong

One `with` statement manages two files and closes both. Even though an error interrupted the block, the file was closed on the way out: that guarantee is the reason to use `with`.
