import contextlib, io, re
import pytest
from pathlib import Path

Path("test_fim.py").write_text('''
import hashlib, hmac, json, os, stat, sys
import pytest

def scan(root):
    return {p.relative_to(root).as_posix(): {"sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
                                             "mode": stat.filemode(p.stat().st_mode)}
            for p in sorted(root.rglob("*")) if p.is_file()}

def diff(old, new):
    out = sorted(f"added {p}" for p in new.keys() - old.keys()) + sorted(f"deleted {p}" for p in old.keys() - new.keys())
    out += sorted(f"{f} {p}" for p in old.keys() & new.keys() for f in ("sha256", "mode") if old[p][f] != new[p][f])
    return out

def sign(data):
    return hmac.new(os.environ["FIM_KEY"].encode(), json.dumps(data, sort_keys=True).encode(), "sha256").hexdigest()

@pytest.fixture
def tree(tmp_path):
    (tmp_path / "etc").mkdir()
    (tmp_path / "etc" / "sshd_config").write_text("PermitRootLogin no\\n")
    return tmp_path

def test_unchanged_tree_reports_nothing(tree):
    assert diff(scan(tree), scan(tree)) == []

def test_content_change(tree):
    before = scan(tree)
    (tree / "etc" / "sshd_config").write_text("PermitRootLogin yes\\n")
    assert diff(before, scan(tree)) == ["sha256 etc/sshd_config"]

def test_added_and_deleted(tree):
    before = scan(tree)
    (tree / "etc" / "sshd_config").unlink()
    (tree / "x.sh").write_text("evil")
    assert diff(before, scan(tree)) == ["added x.sh", "deleted etc/sshd_config"]

@pytest.mark.skipif(sys.platform == "win32", reason="no Unix permission bits")
def test_mode_change(tree):
    before = scan(tree)
    (tree / "etc" / "sshd_config").chmod(0o666)
    assert diff(before, scan(tree)) == ["mode etc/sshd_config"]

def test_signature_detects_tampering(tree, monkeypatch):
    monkeypatch.setenv("FIM_KEY", "test-only-key")
    baseline = scan(tree)
    signature = sign(baseline)
    baseline["etc/sshd_config"]["sha256"] = "0" * 64
    assert not hmac.compare_digest(sign(baseline), signature)
''')
out = io.StringIO()
with contextlib.redirect_stdout(out):
    pytest.main(["-v", "-p", "no:cacheprovider", "test_fim.py"])
for line in out.getvalue().splitlines():
    if "PASSED" in line or "FAILED" in line or "SKIPPED" in line:
        print(re.sub(r"\s+\[\s*\d+%\]", "", line).replace("test_fim.py::", ""))