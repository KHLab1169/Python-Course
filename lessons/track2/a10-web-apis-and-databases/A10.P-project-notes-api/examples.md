# Examples for A10.P

## Worked example: Protecting a route with a dependency

Authentication lives in one dependency, so endpoints never parse headers themselves. The project replaces the dict with hashed passwords and a tokens table, but the shape stays the same.

## Example 1: Tokens, a current-user dependency and per-owner notes

Passwords are stored as salted scrypt hashes and compared in constant time. Logging in returns a random token; the `current_user` dependency guards every notes route. Ben gets 404 for Ada's note, so he cannot even learn it exists, and a request without a token gets 401.

## Example 2: Testing the security rules explicitly with pytest

One table lists every access rule with its reason, and each row becomes its own test. In the real project, `read_note` would be a TestClient request; the point is that "someone else's note", "no token" and "forged token" are tested deliberately, because they are exactly what attackers try.
