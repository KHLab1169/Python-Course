import hashlib
from datetime import date

def fingerprint(rule, path, secret):
    return hashlib.sha256(f"{rule}:{path}:{secret}".encode()).hexdigest()[:16]

findings = [
    ("aws-access-key", "tests/fixtures/fake_aws.py", "AKIAIOSFODNN7EXAMPLE"),
    ("assigned-secret", "config/dev.toml", "dev-only-password-1"),
    ("github-token", "scripts/deploy.sh", "ghp_" + "Z9" * 18),
]
allowlist = {
    fingerprint(*findings[0]): {"reason": "AWS documentation example key", "expires": date(2027, 6, 1)},
    fingerprint(*findings[1]): {"reason": "local dev only", "expires": date(2026, 10, 1)},
}

today = date(2026, 11, 20)
for rule, path, secret in findings:
    fp = fingerprint(rule, path, secret)
    entry = allowlist.get(fp)
    if entry and entry["expires"] >= today:
        status = f"accepted ({entry['reason']}, until {entry['expires']})"
    elif entry:
        status = f"REPORTED: allowlist entry expired {entry['expires']}"
    else:
        status = "REPORTED: new finding"
    print(f"{fp}  {path:28} {status}")