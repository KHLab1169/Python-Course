# Protect the baseline

Sign the baseline with HMAC using a key from an environment variable, and refuse to compare against a baseline whose signature does not match.

Write `get_key()`, which reads INTEGRITY_GUARD_KEY and raises an error naming it when it is missing, `save_signed(data, path, key)` and `load_signed(path, key)`. The data is the baseline as a dictionary that JSON can hold, and key is bytes.

## Hints

- Serialise the payload canonically (sorted keys, no extra spaces) so the same data always produces the same bytes.
- Sign with hmac.new(key, data, hashlib.sha256) and store the hex signature next to the payload.
- On load, recompute the signature and compare with hmac.compare_digest; raise a specific exception when it does not match.

## Explanation

An attacker who changes a protected file could also edit the baseline to hide it; the signature makes that edit detectable unless they also have the key. Reading the key from an environment variable keeps it out of the repository and the watched folders. Using == instead of compare_digest, or signing non-canonical JSON, are the two classic mistakes here.

## Checklist

- Sign the baseline with HMAC using a key from an environment variable, and refuse to compare against a baseline whose signature does not match
- The signature is compared with hmac.compare_digest, and the key is never written to the baseline
- Editing one character of the baseline makes the check refuse to run
- pytest passes on a fresh clone
- The code is split into functions with clear names, and has no leftover debug prints
