# Build the app

Build the shelf package around the worked example's rules.py: create_app() with a config class (and TestingConfig) and settings from the environment; extensions for the database, logins and CSRF; User and Book models; an auth blueprint (register, log in, log out) and a books blueprint (the list page, add, change status and rating, delete) following your plan; and /health.

Write the tests with Flask's test client in conftest.py and test files: access for every private route, adding (including errors and duplicates), the three groups in order, status changes (leaving done clears the rating), deleting, ownership with the database unchanged, escaping, CSRF, and /health. Aim for full coverage of the package.

## Hints

- The list page and the add form are one template: on a bad add, render it again with status 400, the submitted values and the problems.
- Group in Python: a dict from status to a list, filled from one query ordered by func.lower(Book.title).
- For the duplicate check, load the person's books and use same_book from rules.py, or compare func.lower in the query.
- /health can run db.session.execute(text("select 1")) inside try/except and answer 503 if it fails.

## Explanation

The routes stay short because each one does the same four things: load the person's book (or 404), check the values with rules.py, change and commit, redirect. Ownership lives in one helper, so no route can forget it. The tests mirror the plan: tables for access, two clients for ownership, and database checks after every change, with the rules' edge cases already covered by fast unit tests.

## Checklist

- The package: factory, config, extensions, models, auth and books blueprints, /health
- Every form has a CSRF token; every change redirects; every book route checks the owner
- Leaving done clears the rating; duplicates are refused per person
- Tests for access, adding, grouping, status, deleting, ownership, escaping, CSRF and /health pass, with full coverage
