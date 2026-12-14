# Examples for A10C.P

## Worked example: A page object and the first tests for the shift board

`ShiftBoardPage` chose the day with `Select`, set the time fields with JavaScript, and waited for each form to load a new page, so the tests only state what they do and what they expect. The second test seeded its shifts through the API, the fast door, and used the browser only to split the tips and read the result.
