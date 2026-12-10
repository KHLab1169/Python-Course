# Logins done safely: password hashes, sessions and tokens

Store passwords as salted, slow hashes, compare secrets in constant time, and understand how signed tokens (the idea behind JWT) and sessions keep a user logged in.

## Idea

**Authentication** answers "who are you?" and **authorisation** answers "what may you do?". For the first, the server must check a password without ever storing it. It stores a **hash**: the output of a one-way function. A plain fast hash (SHA-256) is not enough, because attackers who steal the table can try billions of guesses a second and precomputed tables cover common passwords. So each password gets a random **salt** (stored next to the hash) and the hash is made with a deliberately slow **key-derivation function**: Argon2id is today's first choice, with scrypt, bcrypt and PBKDF2 also accepted. Never invent your own scheme, and never use encryption for passwords: encryption can be reversed.

After login the server must remember the user between requests. With **sessions**, it stores a record and gives the browser a random session ID in a cookie (set `HttpOnly`, `Secure` and `SameSite`). With **tokens**, it gives the client a signed statement such as a **JWT**: a payload ("user 42, expires at 15:00") plus an HMAC or public-key signature. Any server holding the key can verify it without a database lookup, but a token cannot easily be revoked before it expires, so tokens are kept short-lived and paired with a refresh token.

**OAuth 2.0** and **OpenID Connect** are how "Log in with Google or GitHub" works: your app never sees the password; it receives a token from the provider. In all of these, compare secrets with `hmac.compare_digest` (constant time), send everything over HTTPS, and remember that the checks belong on the server: never trust a role or user ID just because the client sent it.

## How

- Store `salt + slow hash`, never the password; verify by hashing the attempt with the same salt.
- Use a maintained library in real code: argon2-cffi or passlib for passwords, PyJWT for tokens.
- Sessions: random ID in an HttpOnly, Secure cookie; data on the server; easy to revoke.
- Tokens: signed payload with an expiry; verify the signature first, then the expiry.
- Check permissions on the server for every request.

## Common mistakes

**Storing passwords in plain text or with a fast hash.** Use Argon2, scrypt, bcrypt or PBKDF2 with a salt.

**Putting secrets in a token body.** It is base64, not encryption.

**Tokens that never expire.** A stolen token then works for ever.

**Trusting the client.** A hidden form field or a role in a request is not proof; check on the server.

## Key points

- Passwords: salted, slow, one-way hashes; compare in constant time.
- Sessions keep state on the server; tokens carry signed state to the client.
- A signature proves a token was not changed; it does not hide the contents.
- Authentication is who you are; authorisation is what you may do.
