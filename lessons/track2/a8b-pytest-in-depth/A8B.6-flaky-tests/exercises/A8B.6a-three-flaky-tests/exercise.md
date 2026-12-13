# Three flaky tests

Needs: pip install pytest pytest-randomly pytest-repeat

A login-session module has three functions: start_session(user) returns a token and stores it in a module-level dict, is_valid(token, now) is True for 30 minutes after the session started, and make_token() builds a 6-character code from letters and digits with random. Its suite has three flaky tests:

- test_logout removes "ann"'s session, and test_session_count expects exactly one session: it depends on which ran first;
- test_session_expires starts a session with a lifetime of one second, sleeps for one second, and checks that it has expired;
- test_token_has_a_digit assumes every token contains at least one digit.

Write the module and the suite with those three problems. Reproduce each one: pytest-randomly with several seeds for the first, a slow machine (or time.sleep(0.99) instead of 1) for the second, and pytest-repeat --count 200 for the third. Then fix each cause, in the tests and in the module, so the suite passes under random order and many repeats.

## Hints

- A fixture that gives every test an empty sessions store, or better, a Sessions class whose instance a fixture creates, removes the order dependence.
- Let start_session take the start time and is_valid take now, both as plain numbers or datetimes, so the expiry test passes them in and never sleeps.
- For the token, decide what the rule is. If tokens must contain a digit, make make_token guarantee it (and test that with a seeded Random over many tokens); if not, the test is wrong.
- pytest --randomly-seed=1 repeats one order; pytest --count 200 -x stops at the first failure.

## Explanation

Each flake had a different cause: shared state, the real clock, and unseeded randomness that tested a rule the code never promised. The fixes made each test control its inputs: its own store, the time passed in, a seeded generator. The token case shows that some flakes are real bugs: a user could have received a token without a digit, so the code was fixed, not only the test.

## Checklist

- The order dependence is gone: the suite passes with several pytest-randomly seeds
- No test sleeps; start time and now are passed in
- make_token's rule is decided, enforced in the code and tested with a seeded Random
- pytest --count 200 passes
