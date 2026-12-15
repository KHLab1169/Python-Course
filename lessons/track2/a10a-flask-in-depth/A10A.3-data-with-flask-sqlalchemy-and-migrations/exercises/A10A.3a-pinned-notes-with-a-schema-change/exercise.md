# Pinned notes, with a schema change

Start from the worked example's notes package. Add a pinned column to Note (a boolean, false by default, with a server default so existing rows get a value) and create the migration with flask db migrate; read the script before you run flask db upgrade.

Then change the API: POST /api/notes accepts an optional "pinned" (it must be true or false if given; anything else is a 400); PATCH /api/notes/ID with {"pinned": true or false} pins or unpins a note and returns it (404 if it doesn't exist, 400 for a missing or non-boolean value); and GET /api/notes lists pinned notes first, then the rest, newest first within each group. The notes page at / shows them in the same order. Every note's JSON includes "pinned".

Write test_notes.py with an app fixture that creates the tables in an in-memory database, and test each rule.

## Hints

- isinstance(value, bool) is the check: 1 and "true" aren't booleans in JSON terms.
- order_by(Note.pinned.desc(), Note.id.desc()) puts True before False, newest first.
- Keep the create_all call in the test fixture, inside with app.app_context(); the migration is for real databases.
- After the migration, flask --app notes db upgrade on an existing notes.db keeps its notes and gives them pinned = false.

## Explanation

The migration changes the real database without losing data, and the server default fills the new column for rows that existed before. Checking for a real boolean, instead of anything truthy, keeps the API's contract strict, so a client that sends "false" as a string finds out at once instead of pinning the note by accident. The ordering lives in one function, listed_notes, which both the page and the API use, so they can't drift apart.

## Checklist

- Note has a pinned column; the migration was generated, read, and applied
- POST and PATCH accept only true or false for pinned; PATCH answers 404 for a missing note
- GET lists pinned notes first, newest first within each group
- test_notes.py uses an in-memory database and covers each rule
