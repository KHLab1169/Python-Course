# Schema

Create the messages table (id, subject, sender, text, reply_to, created) in SQLite and insert three sample messages.

Save the database in `board.db`.

## Hints

- Each message needs an id, a subject, a sender, the text, a reply_to column holding the id of the message it answers (empty for a new thread), and a created time.
- INTEGER PRIMARY KEY AUTOINCREMENT gives every row its own id, and DEFAULT CURRENT_TIMESTAMP fills in the time for you. Use CREATE TABLE IF NOT EXISTS so the script can run twice.
- Insert with ? placeholders. After inserting the first message, cursor.lastrowid gives you its id to use as reply_to for the second. Remember conn.commit().

## Explanation

reply_to is what turns a flat table into threads: a reply stores the id of its parent, and a new thread leaves it empty (NULL). lastrowid gives you the id the database just chose, so you never have to guess it. Checking the row count first stops the samples from being added again every time you run the script. Forgetting commit() is the classic mistake: everything looks fine until you reopen the file and the rows are gone.

## Checklist

- Create the messages table (id, subject, sender, text, reply_to, created) in SQLite and insert three sample messages
- The table has all six columns, with AUTOINCREMENT ids and a default created time
- Running the script twice doesn't duplicate the sample messages
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
