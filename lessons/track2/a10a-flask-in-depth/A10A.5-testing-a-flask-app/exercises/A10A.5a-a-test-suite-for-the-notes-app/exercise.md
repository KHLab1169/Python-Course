# A test suite for the notes app

Write the full test suite for A10A.4's notes package (the worked example's version, with add and edit), starting from this lesson's conftest.py. Cover: every private route redirecting logged-out visitors to the login page; logging in (good password, wrong password, unknown user, and a safe and an unsafe next); logging out ending the session; adding a note (stored for the right owner, text escaped on the page, empty and 501-character text refused with 400); editing your own note; and editing someone else's note giving 404 with the stored text unchanged. Keep one test with CSRF switched on.

Run it with pytest --cov=notes --cov-report=term-missing (pip install pytest-cov) and add tests until auth.py and pages.py are fully covered.

## Hints

- For the logout test: after POST /logout, GET / should redirect to the login page again.
- Log in with next=/ and with next=//evil.example; both should end at "/", but for different reasons; also try next=/notes-page-that-does-not-exist to see a safe path followed.
- Check the owner of a stored note inside app.app_context() with db.session.get(Note, 1).owner_id.
- term-missing lists the line numbers no test reached; each is a behaviour without a test.

## Explanation

The suite checks each rule at the cheapest level: access rules as a table, ownership through two logged-in clients, and stored data through the database. Coverage isn't the goal in itself, but a missed line in auth.py or pages.py is usually a rule nobody tested, such as the length check on edit. Because every test builds its own app, the suite can run in any order and in parallel.

## Checklist

- Every private route is in a table of logged-out checks
- Login, logout, next, adding, editing and ownership each have tests that check stored data where it matters
- One test with CSRF switched on
- pytest --cov shows auth.py and pages.py fully covered
