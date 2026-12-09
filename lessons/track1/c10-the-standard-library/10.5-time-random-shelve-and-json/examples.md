# Examples for 10.5

## Worked example: Random numbers, dates, JSON and a shelf

random.seed makes the output repeatable, which is useful while testing; leave it out for real games. The visits count grows by one each time you run the program, because shelve keeps it in a file.

## Example 1: Dates and time spans

Adding a `timedelta` handles month lengths for you. `strptime` reads a date in a stated format and `strftime` writes one; `%A` is the weekday name and `%B` the month name. Fixed dates keep the output the same whenever you run it.

## Example 2: Repeatable randomness and saving data as JSON

With the same seed the "random" values are identical on every run, which makes programs testable. JSON writes the dictionary as readable text and reads it back to an equal dictionary; notice `False` becomes `false` in the file.
