# Search a file

Print every line that contains a given word, with its line number, reading the file lazily.

## Hints

- Ask for the word with input(), then loop over the open file with enumerate(f, start=1).
- Compare in lower case on both sides so "Python" matches "python".
- Keep a count of matches and print a message when there were none.

## Explanation

The for loop never loads the whole file, so this works on huge log files too. Note that in checks for the text anywhere, so searching for "cat" also finds "concatenate"; a regular expression with \b around the word fixes that.
