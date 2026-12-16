# A smoke test for every rollout

Write smoke.py URL: a script that checks a deployed reading list app does its main job, and exits with 0 if it does and 1 if not, printing one line per step. It first waits for /health to answer {"status": "ok"}, retrying for up to 60 seconds; then checks that /login loads; then registers a new user with a random name, adds a book, and checks the book appears on the list page. Use only the standard library, so it runs anywhere Python does, and give every request a timeout.

Write test_smoke.py that runs it against a small fake app started on a free port in a thread (the standard library's http.server is enough): one that works, one whose health check never becomes ok, and one where the book never appears.

The form at / posts to /books with the fields title, author, status (to-read, reading or done) and rating. A username is 3 to 20 letters or digits and a password at least 12 characters.

## Hints

- urllib.request with an HTTPCookieProcessor keeps the login cookie between requests, like a browser.
- The test client in A10A switched CSRF off; the real app has it on, so read the csrf_token from each form before posting it.
- Make the waiting time a parameter, so the tests don't wait 60 seconds for the failing health check.
- A random name like "smoke" + secrets.token_hex(4) never collides with a real user, and shows up clearly in the data.

## Explanation

A smoke test checks the few things that must work after every deployment, through the same door real users use. Waiting for health with a deadline turns "kubectl said Running" into "the app answers", and the register-and-add flow proves the database, the secret key (sessions and CSRF tokens are signed with it) and the volume all work together. Testing it against fake apps means you can trust its failures: when it says the deployment is broken, it is.

## Checklist

- smoke.py waits for health with a deadline, then checks login, registration and adding a book
- Standard library only; every request has a timeout; CSRF tokens are read from the forms
- Exit code 0 or 1, one line per step
- test_smoke.py with a working fake, a never-healthy fake and a broken fake
