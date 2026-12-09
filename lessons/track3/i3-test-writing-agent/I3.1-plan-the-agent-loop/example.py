import subprocess
import sys

def run(code: str, timeout: float) -> str:
    try:
        proc = subprocess.run([sys.executable, "-c", code], capture_output=True,
                              text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return f"stopped after {timeout} s"
    return f"exit {proc.returncode}: {(proc.stdout or proc.stderr).strip().splitlines()[-1]}"

print(run("print(2 + 2)", timeout=5))
print(run("1 / 0", timeout=5))
print(run("while True: pass", timeout=1))
