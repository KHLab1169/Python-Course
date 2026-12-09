# Password hashes and signed tokens

Write four functions with the standard library (hashlib, hmac, os, json, base64).

hash_password(password, salt=None):
- Uses hashlib.pbkdf2_hmac("sha256", password bytes, salt, 100_000).
- With salt=None, makes 16 random bytes with os.urandom.
- Returns salt and hash in hex, joined by $: "salt_hex$hash_hex".

verify_password(password, stored) returns True only for the right password. A malformed stored value returns False. Compare with hmac.compare_digest.

make_token(payload, secret, now, ttl=3600):
- Adds "exp": now + ttl to a copy of the payload dictionary.
- body = URL-safe base64 of the JSON (sort_keys=True), without = padding.
- signature = URL-safe base64 (no padding) of HMAC-SHA256 of body with the secret.
- Returns body + "." + signature.

read_token(token, secret, now) returns the payload dictionary (including exp). It raises ValueError when the token is malformed, when the signature does not match (check this before decoding the body), or when now >= exp.

now is passed in as a number of seconds so the tests can control time.

## Hints

- hash_password: salt = salt or os.urandom(16) is nearly right, but use 'is not None' so an explicit salt always wins; return salt.hex() + "$" + digest.hex().
- verify_password: split the stored value at $, rebuild the hash with the same salt and compare the two strings with hmac.compare_digest; catch ValueError for malformed input.
- Tokens: body = base64.urlsafe_b64encode(json bytes).decode().rstrip("="); signature = the same encoding of hmac.new(secret.encode(), body.encode(), hashlib.sha256).digest(). To decode, add the padding back: body + "=" * (-len(body) % 4).

## Explanation

Hashing with a per-user salt and many rounds is what turns a stolen password table from a disaster into a slow, expensive problem for the attacker. The token is the core of a JWT: the server signs the payload with a secret only it knows, so it can trust the payload later without storing anything, and any change to the body breaks the signature. Check the signature before reading the body, and always include an expiry. In real projects use a maintained library (argon2-cffi, PyJWT) rather than your own code, but knowing what is inside makes you able to use and review them.
