import json
import sys

EXIT_SECRETS, EXIT_DEPS, EXIT_ERROR = 1, 2, 4

def run(findings, fmt="text", out=sys.stdout):
    code = 0
    if any(f["kind"] == "secret" for f in findings):
        code |= EXIT_SECRETS
    if any(f["kind"] == "dependency" for f in findings):
        code |= EXIT_DEPS
    if fmt == "json":
        print(json.dumps({"findings": findings, "exit_code": code}, indent=1, ensure_ascii=False), file=out)
    else:
        for f in findings:
            print(f"{f['file']}:{f.get('line', '-')}: {f['rule']} {f['message']}", file=out)
    return code

secret = {"kind": "secret", "rule": "aws-access-key", "file": "settings.py", "line": 2, "message": "AKIA…(20 chars)"}
dep = {"kind": "dependency", "rule": "GHSA-h5c8-rqwp-cp95", "file": "uv.lock", "message": "jinja2 3.1.2 -> upgrade to 3.1.3"}

for label, findings in [("clean", []), ("secret only", [secret]), ("dependency only", [dep]), ("both", [secret, dep])]:
    import io
    code = run(findings, out=io.StringIO())
    print(f"{label:16} exit {code}  secrets={bool(code & EXIT_SECRETS)} deps={bool(code & EXIT_DEPS)}")
run([secret, dep], fmt="json")