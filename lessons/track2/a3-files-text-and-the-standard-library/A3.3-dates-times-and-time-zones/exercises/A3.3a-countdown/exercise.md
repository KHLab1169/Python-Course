# Countdown

days_until(date_string) with a friendly message for dates in the past.

## Hints

- date.fromisoformat('2026-12-25') parses the string; subtracting two dates gives a timedelta.
- The .days attribute of the difference is an int that can be negative.
- Accept an optional today argument so you can test the function without depending on the real date.

## Explanation

Working with date objects instead of datetimes avoids partial-day surprises: the difference between two dates is always whole days. Passing today in as a parameter is a small form of dependency injection that makes the function testable. Writing date.today() as a default value in the signature would be a bug, because defaults are evaluated once when the function is defined.
