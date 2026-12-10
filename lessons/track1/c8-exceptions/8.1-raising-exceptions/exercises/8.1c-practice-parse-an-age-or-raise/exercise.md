# Practice: Parse an age, or raise

Write parse_age(text) that turns text into an age, raising ValueError with a clear message when that is impossible.

Specification:
- Surrounding spaces are ignored.
- If the text is not a whole number, raise ValueError with a message containing "whole number".
- If the number is below 0 or above 150, raise ValueError with a message containing "between 0 and 150".
- Otherwise return the age as an int.

Examples:
- parse_age("42") returns 42
- parse_age(" 7 ") returns 7
- parse_age("forty") raises ValueError("... whole number ...")

Edge cases: 0 and 150 are valid; -1 and 151 are not; 12.5 is not a whole number.

## Hints

- Strip the spaces first, then check the text before converting.
- A leading minus sign is allowed in the text, so check text.lstrip("-").isdigit().
- Check the range after converting, with 0 <= age <= 150.

## Explanation

Raising ValueError with a message that says what was expected turns bad input into a helpful error. The minus sign case is subtle: "-1" is a whole number but out of range, so it must reach the range check and get the right message.
