# Password

Require a password before saving, checked against a stored hash rather than plain text.

Read the hash from the environment variable `EDITOR_PASSWORD_HASH`. The form field is called `password`, and a wrong password gives status 403. If you keep several files in the box, put the app last.

## Hints

- Never put the password itself in your code. Store a hash made with werkzeug.security.generate_password_hash, and check typed passwords with check_password_hash.
- Write a tiny make_hash.py that asks for a password with getpass and prints the hash. Read the hash in app.py from an environment variable with os.environ.get.
- Add a password input to the edit form. In save(), if check_password_hash fails, show the page again with an error message and status 403, and do not write the file.

## Explanation

A hash is a one-way scramble: the server can check a password against it but cannot recover the password, so a leaked file does not reveal it. Keeping the hash in an environment variable keeps it out of your code and out of version control. The failed-save page shows the text again so a typo in the password does not throw away your edits. Hashes contain $ characters, so wrap them in single quotes when you set the variable in a shell.

## Checklist

- Require a password before saving, checked against a stored hash rather than plain text
- Only a hash is stored, read from an environment variable, never the password itself
- A wrong or missing password refuses the save without saying which part was wrong
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
