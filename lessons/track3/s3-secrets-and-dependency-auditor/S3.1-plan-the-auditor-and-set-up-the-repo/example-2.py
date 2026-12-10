import re

RULES = {
    "aws-access-key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "github-token": re.compile(r"\bghp_[A-Za-z0-9]{36}\b"),
    "private-key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "assigned-secret": re.compile(r"(?i)\b\w*(?:secret|token|passw(?:or)?d|api_?key)\w*\s*[:=]\s*['\"]([^'\"]{8,})['\"]"),
}
PLACEHOLDERS = re.compile(r"(?i)^(changeme|x+|\*+|<.*>|your[-_].*|example.*|dummy.*)$")

def mask(s):
    return f"{s[:4]}…({len(s)} chars)"

def scan(filename, text):
    for lineno, line in enumerate(text.splitlines(), 1):
        if "audit: ignore" in line:
            continue
        for rule, pattern in RULES.items():
            for m in pattern.finditer(line):
                value = m.group(1) if m.groups() else m.group(0)
                if PLACEHOLDERS.match(value):
                    continue
                yield f"{filename}:{lineno} {rule}: {mask(value)}"

code = '''AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
db_password = "hunter2-but-longer"
api_key = "<your-api-key>"
token = "changeme"
GITHUB = "ghp_''' + "a1B2" * 9 + '''"
test_secret = "fixture-value-123"  # audit: ignore
greeting = "hello world, nothing to see"
'''
for finding in scan("settings.py", code):
    print(finding)