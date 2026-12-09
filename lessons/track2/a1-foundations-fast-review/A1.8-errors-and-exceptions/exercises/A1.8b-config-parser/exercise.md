# Config parser

Parse key=value lines. Raise a ValueError naming the line number for malformed lines. Ignore blanks and # comments.

## Hints

- Loop over text.splitlines() with enumerate(..., start=1) to know the line number.
- Skip lines that are empty after .strip() or start with #. Split the rest with line.partition("=").
- partition returns an empty separator when there is no '='. Raise ValueError with the line number in that case or when the key is empty.

## Explanation

partition splits on the first '=' only, so values may contain '=' themselves. Including the line number and the raw text in the error tells the user exactly what to fix. Stripping both key and value makes 'port=5432' and 'port = 5432' equivalent.
