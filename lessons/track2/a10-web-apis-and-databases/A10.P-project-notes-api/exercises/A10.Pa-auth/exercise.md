# Auth

Users, hashed passwords and token authentication.

## Hints

- You need two tables: users (username, password hash) and tokens (random token, user id, expiry). Never store the password itself.
- hashlib.scrypt with a random per-user salt is a solid standard-library password hash; store salt and digest together and compare with hmac.compare_digest. secrets.token_urlsafe(32) makes unguessable tokens.
- Write a current_user dependency that reads the Bearer token (fastapi.security.HTTPBearer), looks it up, checks the expiry and raises 401 otherwise. Register returns 201 or 409; login returns a token or 401.

## Explanation

Hashing with a unique salt means two users with the same password get different hashes and a leaked table cannot be reversed with a lookup table; scrypt is deliberately slow to make guessing expensive. Opaque random tokens stored server-side are simple and can be revoked instantly (logout deletes the row), which a stateless JWT cannot do without extra machinery. Login gives the same 401 for an unknown user and a wrong password so attackers cannot discover usernames.

## Checklist

- Users, hashed passwords and token authentication
- Passwords are stored as a salted scrypt hash and compared with hmac.compare_digest
- Tokens are random, expire, and a missing or wrong token gets 401
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
