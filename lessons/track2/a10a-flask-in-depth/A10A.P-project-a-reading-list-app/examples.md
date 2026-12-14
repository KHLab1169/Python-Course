# Examples for A10A.P

## Worked example: The book rules and their tests

`check_book` takes the values as the form sends them, all strings, and returns the cleaned values and a dictionary of problems. The rating rule depends on the status, so it's checked after both are known. No Flask is involved, so the tests are plain function calls: 23 cases in well under a second. Exercise A10A.Pb builds the app around this module.
