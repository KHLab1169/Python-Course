# Domain from URL

From the string 'https://www.python.org', use slicing to get 'python'.

## Hints

- Count the characters in 'https://www.' to find where 'python' starts.
- The slice stops just before its end position, so the end is the position of the dot after python.
- You can also count from the end: '.org' is the last four characters, so an end of -4 drops it.

## Explanation

The end position is not included, which is why 12:18 gives exactly the six letters of python. Counting from the end with -4 keeps working even if the middle part had a different length. Off-by-one errors are the usual trouble with slices, so test your slice at the prompt first.
