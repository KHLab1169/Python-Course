# --- src/repo_auditor/cli.py ---
"""repo-auditor command line. Exit code: 0 clean, +1 secrets, +2 vulnerable deps."""
import argparse
from pathlib import Path

from repo_auditor.baseline import load_baseline, new_findings
from repo_auditor.deps import find_dependencies
from repo_auditor.history import scan_history
from repo_auditor.osv import OSV_URL, OSVClient, Vulnerability
from repo_auditor.scan import Finding, scan_file, scan_tree

EXIT_SECRETS = 1
EXIT_DEPS = 2


def exit_code(findings: list, vulnerabilities: list) -> int:
    """0 when clean, plus 1 for secrets and 2 for vulnerable dependencies."""
    return (EXIT_SECRETS if findings else 0) | (EXIT_DEPS if vulnerabilities else 0)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="repo-auditor")
    ap.add_argument("paths", nargs="*", default=["."], help="folders or files to scan")
    ap.add_argument("--history", action="store_true", help="also scan git history")
    ap.add_argument("--deps", action="store_true", help="check dependencies with OSV")
    ap.add_argument("--baseline", type=Path, default=Path(".repo-auditor-baseline.json"))
    ap.add_argument("--osv-url", default=OSV_URL)
    args = ap.parse_args(argv)

    findings: list[Finding] = []
    for p in map(Path, args.paths):
        if p.is_dir():
            findings += scan_tree(p)
            if args.history:
                findings += scan_history(p)
        else:
            findings += scan_file(p)
    findings = new_findings(findings, load_baseline(args.baseline))

    for f in findings:
        print(f"SECRET  {f}")

    vulnerabilities: list[Vulnerability] = []
    if args.deps:
        root = next((Path(p) for p in args.paths if Path(p).is_dir()), Path("."))
        pinned, unpinned = find_dependencies(root)
        vulnerabilities = OSVClient(args.osv_url).check(pinned)
        for v in vulnerabilities:
            fix = f"upgrade to {v.fixed}" if v.fixed else "no fixed version yet"
            print(f"VULN    {v.package}=={v.version} {v.id}: {v.summary} ({fix})")
        for name in unpinned:
            print(f"NOTE    {name} is not pinned, so it was not checked")

    code = exit_code(findings, vulnerabilities)
    print("clean" if code == 0 else f"exit code {code}")
    return code


if __name__ == "__main__":
    raise SystemExit(main())

# --- pyproject.toml ---
[project]
name = "repo-auditor"
version = "0.1.0"
requires-python = ">=3.12"

[project.scripts]
repo-auditor = "repo_auditor.cli:main"

[build-system]
requires = ["setuptools>=69"]
build-backend = "setuptools.build_meta"

# --- tests/test_cli.py ---
from pathlib import Path

import pytest

from repo_auditor.cli import main
import fake_osv


@pytest.fixture
def osv_url():
    server, url = fake_osv.start()
    yield url
    server.shutdown()


def test_exit_codes(repo: Path, osv_url: str, capsys) -> None:
    clean = repo / "clean"
    clean.mkdir()
    (clean / "app.py").write_text("print('hi')\n")
    assert main([str(clean)]) == 0

    assert main([str(repo)]) == 1                                  # secret in app.py

    (clean / "requirements.txt").write_text("flask==2.0.1\nrequests>=2\n")
    assert main([str(clean), "--deps", "--osv-url", osv_url]) == 2

    (repo / "requirements.txt").write_text("flask==2.0.1\n")
    assert main([str(repo), "--deps", "--osv-url", osv_url]) == 3
    out = capsys.readouterr().out
    assert "upgrade to 2.2.5" in out and "ghp_" in out and "a1B2a1B2" not in out


def test_single_file_mode(repo: Path) -> None:
    assert main([str(repo / "app.py")]) == 1
