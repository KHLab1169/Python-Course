# pip install detect-secrets, then run: python example.py
import json
import pathlib
import subprocess
import tempfile

FILES = {
    "settings.py": (
        'API_KEY = "demo_9fQ2vL8xR4mZ7pW1nB6cY3dH5sJ0kE2a"\n'
        'DATABASE_URL = "postgres://app:Tr0ub4dor3xyz@db.internal:5432/app"\n'
        'DEBUG = False\n'
    ),
    "deploy/key.pem": "-----BEGIN RSA PRIVATE KEY-----\nMIIEowIBAAKCAQEAu1SU1LfVLPHCozMxH2Mo\n-----END RSA PRIVATE KEY-----\n",
    "tests/test_client.py": 'TOKEN = "ghp_aB3dE5gH7jK9mN1pQ3sT5vW7yZ9bC1dF3hJ5"  # pragma: allowlist secret\n',
    ".env.example": "APP_API_KEY=change-me\nDATABASE_URL=postgres://user:password@localhost/app\n",
}

with tempfile.TemporaryDirectory() as folder:
    for name, text in FILES.items():
        path = pathlib.Path(folder, name)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    names = sorted(FILES)
    scan = subprocess.run(["detect-secrets", "scan", *names], cwd=folder, capture_output=True, text=True)
    results = json.loads(scan.stdout)["results"]

for name in names:
    for finding in results.get(name, []):
        print(f"{name}:{finding['line_number']}: {finding['type']}")
print("Files with nothing found:", [name for name in names if name not in results])
