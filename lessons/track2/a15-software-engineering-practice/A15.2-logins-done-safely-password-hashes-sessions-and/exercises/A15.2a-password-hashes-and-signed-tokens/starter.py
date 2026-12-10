import base64
import hashlib
import hmac
import json
import os


def hash_password(password, salt=None):
    """Return 'salt_hex$hash_hex' using PBKDF2-HMAC-SHA256 with 100,000 rounds."""
    pass


def verify_password(password, stored):
    """True when password matches a value made by hash_password."""
    pass


def make_token(payload, secret, now, ttl=3600):
    """Return 'body.signature': the payload plus an expiry time, signed with the secret."""
    pass


def read_token(token, secret, now):
    """Return the payload of a valid, unexpired token; raise ValueError otherwise."""
    pass
