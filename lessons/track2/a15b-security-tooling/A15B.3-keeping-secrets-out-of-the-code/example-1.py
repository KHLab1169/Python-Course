# pip install detect-secrets, then run: python example-1.py (git must be installed)
import pathlib
import subprocess
import tempfile


def run(*command):
    result = subprocess.run(command, cwd=folder, capture_output=True, text=True)
    print("$", " ".join(command))
    print((result.stdout + result.stderr).strip() or "(no output)")
    print("exit code", result.returncode)


with tempfile.TemporaryDirectory() as folder:
    subprocess.run(["git", "init", "-q"], cwd=folder)  # the hook works inside a git repository
    pathlib.Path(folder, "settings.py").write_text('API_KEY = "demo_9fQ2vL8xR4mZ7pW1nB6cY3dH5sJ0kE2a"\n')
    baseline = subprocess.run(["detect-secrets", "scan", "settings.py"], cwd=folder, capture_output=True, text=True)
    pathlib.Path(folder, ".secrets.baseline").write_text(baseline.stdout)
    run("detect-secrets-hook", "--baseline", ".secrets.baseline", "settings.py")

    pathlib.Path(folder, "client.py").write_text('GITHUB_TOKEN = "ghp_Zx8Vb6Nm4Lk2Jh0Gf8Ds6Ap4Qw2Er0Ty8Ui6"\n')
    run("detect-secrets-hook", "--baseline", ".secrets.baseline", "settings.py", "client.py")
