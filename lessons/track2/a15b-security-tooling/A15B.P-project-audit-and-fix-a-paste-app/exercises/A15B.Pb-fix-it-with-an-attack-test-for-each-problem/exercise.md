# Fix it, with an attack test for each problem

Fix every problem in your triage report. Keep the app's behaviour for normal use: the four tests in the worked example must still pass. For each problem, add a test to test_paste.py that performs the attack and checks it no longer works, and run it against the original app first to see it fail.

At the end, Bandit with -ll -ii and Ruff's S rules should report nothing, and your attack tests should cover: template injection in a title, SQL injection in the title and the search, guessable ids and owner tokens, deleting someone else's paste, a malicious prefs cookie, an off-site next, the cookie flags, debug mode and the secret key.

Start from the worked example's paste.py. Keep `app`, `init_db()` and the addresses, and read the secret key from the variable PASTE_SECRET_KEY.

## Hints

- render_template_string("<h1>{{ title }}</h1><pre>{{ body }}</pre>", title=..., body=...) keeps the template constant.
- For the pickle test, build a payload with a class whose __reduce__ returns (os.system, ("touch pwned",)) and check the file never appears.
- An off-site next isn't only //evil.example: browsers read a backslash as a slash and drop tabs and newlines, so /\\evil.example and /%09/evil.example (a tab) lead off the site too. Test them, and refuse anything unprintable.
- Read the owner cookie in delete, compare with the row's owner, and answer 404 for a mismatch.
- For the secret key, test that create_app-style code reads PASTE_SECRET_KEY; app.secret_key can be set from os.environ at import.

## Explanation

Each fix is the safe pattern from the chapter: constant templates, placeholders, JSON instead of pickle, secrets for identifiers, a safe-next check, and an ownership comparison. The attack tests are the real deliverable: they show what each problem was, prove it's gone, and fail loudly if a later change brings it back. Seeing them fail against the original app first is what proves they test the attack.

## Checklist

- Every problem in the report is fixed; the original four tests still pass
- One attack test per problem, seen failing against the original app
- Bandit -ll -ii and ruff --select S report nothing
