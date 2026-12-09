# Examples for P1.2

## Worked example: Writing a page with a template

The page is just a string. Escape every piece of text before it goes into the HTML, and build repeated parts with a loop or a generator expression.

## Example 1: The whole first version

Blocks are now lists of lines, so the code can check whether every line starts with `- ` (that is what `all` does) and build a list. In a real script the input would be `sys.stdin.read()`; a string is used here so the example runs.

## Example 2: Reading standard input like a command-line tool

Replacing `sys.stdin` with a StringIO simulates input redirection so the example runs here. In a real terminal you would leave that line out and run `python count.py < notes.txt`; the rest of the program is identical.
