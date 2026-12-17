# Post

A form to post a new message or a reply, saved with a placeholder query.

The database is `board.db`. The form is at `/post` and has the fields `subject`, `sender`, `text` and `reply_to`, which is empty for a new thread.

## Hints

- One /post route can handle both the empty form (GET) and the submitted form (POST). Allow both with methods=["GET", "POST"] and check request.method.
- For a reply, link to /post?reply_to=3. Keep that id in a hidden field so it is sent again with the form. request.values reads it from either place.
- Insert with ? placeholders, then redirect to the new message's page using cur.lastrowid. Re-show the form with an error if a field is empty.

## Explanation

Placeholders keep whatever people type from being treated as SQL, so a subject like '); DROP TABLE messages; -- is stored as plain text. Redirecting after a successful post means refreshing the page will not post the message twice. Using the connection in a with block commits the insert automatically when the block finishes.

## Checklist

- A form to post a new message or a reply, saved with a placeholder query
- The insert uses ? placeholders, so a subject with quotes or SQL is stored as plain text
- After posting it redirects, and a reply keeps its reply_to through a hidden field
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
