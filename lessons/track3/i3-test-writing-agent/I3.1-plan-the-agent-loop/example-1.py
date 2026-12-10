import os
import subprocess
import sys
import tempfile
from pathlib import Path

os.environ["ANTHROPIC_API_KEY"] = "sk-not-for-generated-code"

def run_untrusted(code, timeout=2.0):
    scratch = Path(tempfile.mkdtemp(prefix="agent-"))
    (scratch / "generated.py").write_text(code)
    env = {"PATH": os.environ.get("PATH", ""), "PYTHONDONTWRITEBYTECODE": "1"}      # no secrets
    try:
        proc = subprocess.run([sys.executable, "-I", "generated.py"], cwd=scratch, env=env,
                              capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return "timeout: killed after %.0fs" % timeout
    out = (proc.stdout + proc.stderr).strip().splitlines()
    return f"exit {proc.returncode}: {out[-1] if out else ''}"

print(run_untrusted("print(sum(range(10)))"))
print(run_untrusted("while True: pass"))
print(run_untrusted("import os; print(os.environ.get('ANTHROPIC_API_KEY', 'no key visible'))"))
print(run_untrusted("import os; print(os.getcwd().split('/')[-1].startswith('agent-'))"))
print(run_untrusted("raise SystemExit('assertion failed')"))