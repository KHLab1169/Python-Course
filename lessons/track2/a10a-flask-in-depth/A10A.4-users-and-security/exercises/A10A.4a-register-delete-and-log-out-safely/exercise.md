# Register, delete, and log out safely

Extend the worked example's notes package. Add a /register page: the username must be 3 to 20 letters or digits and not taken (compare case-insensitively), the password at least 12 characters; on success, store the hashed password, log the new user in and redirect to /. Errors come back with status 400 and a message. Add POST /notes/ID/delete, which deletes the note only if it belongs to the logged-in user (404 otherwise). Logging out stays a POST.

Write test_auth.py with an app made from TestingConfig: registering (each rule, including a taken name in different capitals), the password stored only as a hash, logging in and out, deleting your own note, a 404 for someone else's, and one test with CSRF switched back on that shows a form posted without a token is refused.

## Hints

- username.isalnum() and 3 <= len(username) <= 20; for "not taken", select where func.lower(User.username) == username.lower().
- Reuse own_note_or_404 for delete: it already loads the note and checks the owner.
- In the CSRF test, set app.config["WTF_CSRF_ENABLED"] = True on that test's own app before posting.
- To check the hash, load the user and assert the password isn't in password_hash and check_password works.

## Explanation

Registration repeats the login rules: hash before storing, and never echo the password back. Comparing usernames case-insensitively stops "Ada" and "ada" from being two accounts that look the same to people. Delete goes through the same load-and-check helper as edit, so the ownership rule lives in one place. The CSRF test guards the setting that TestingConfig switches off: without it, nobody would notice if production lost its protection.

## Checklist

- /register checks the username and password rules and logs the new user in
- Passwords are stored only as hashes
- POST /notes/ID/delete only deletes your own notes; 404 for others
- test_auth.py covers registering, logging in and out, deleting, and CSRF
