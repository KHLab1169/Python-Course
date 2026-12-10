import re

AWS_KEY = re.compile(r"\bAKIA[0-9A-Z]{16}\b")

def mask(secret: str) -> str:
    """Keep the first 4 characters so a person can recognise the finding."""
    return secret[:4] + "*" * (len(secret) - 4)

text = """
region = "ca-central-1"
aws_access_key_id = "AKIAIOSFODNN7EXAMPLE"   # the AWS documentation example
note = "AKIA on its own, or AKIAshort, is not a key"
"""

for lineno, line in enumerate(text.splitlines(), start=1):
    for m in AWS_KEY.finditer(line):
        print(f"line {lineno}: aws-access-key {mask(m.group())}")