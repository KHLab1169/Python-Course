import base64
import hashlib
import hmac
import json
import os


def hash_password(password, salt=None):
    """Return 'salt_hex$hash_hex' using PBKDF2-HMAC-SHA256 with 100,000 rounds."""
    salt = salt if salt is not None else b'0123456789abcdef'
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100_000)
    return salt.hex() + "$" + digest.hex()


def verify_password(password, stored):
    """True when password matches a value made by hash_password."""
    try:
        salt_hex, digest_hex = stored.split("$")
        salt = bytes.fromhex(salt_hex)
    except ValueError:
        return False
    return hmac.compare_digest(hash_password(password, salt), stored)


def _b64(data):
    return base64.urlsafe_b64encode(data).decode().rstrip("=")


def _sign(body, secret):
    return _b64(hmac.new(secret.encode(), body.encode(), hashlib.sha256).digest())


def make_token(payload, secret, now, ttl=3600):
    """Return 'body.signature': the payload plus an expiry time, signed with the secret."""
    body = _b64(json.dumps({**payload, "exp": now + ttl}, sort_keys=True).encode())
    return body + "." + _sign(body, secret)


def read_token(token, secret, now):
    """Return the payload of a valid, unexpired token; raise ValueError otherwise."""
    try:
        body, signature = token.split(".")
    except ValueError:
        raise ValueError("malformed token") from None
    if not hmac.compare_digest(signature, _sign(body, secret)):
        raise ValueError("bad signature")
    payload = json.loads(base64.urlsafe_b64decode(body + "=" * (-len(body) % 4)))
    if now >= payload["exp"]:
        raise ValueError("token expired")
    return payload
