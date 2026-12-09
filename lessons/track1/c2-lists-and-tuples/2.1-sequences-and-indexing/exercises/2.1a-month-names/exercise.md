# Month names

Make a list of the 12 month names. Ask the user for a month number (1 to 12) and print its name.

## Hints

- Write the twelve names inside square brackets, separated by commas, each in quotes.
- Read the number with int(input(...)).
- January is at position 0, so the position you want is one less than the number the user typed.

## Explanation

Lists count from 0 but people count months from 1, so number - 1 converts between the two. Forgetting the - 1 is the most common bug here: month 10 would show November, and month 12 would crash with an IndexError.
