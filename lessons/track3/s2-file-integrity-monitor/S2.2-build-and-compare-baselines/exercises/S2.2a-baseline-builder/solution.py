# --- src/integrity_guard/baseline.py ---
"""Hash protected files and save or load a baseline."""

from __future__ import annotations

import hashlib
import json
import stat
from collections.abc import Iterator
from dataclasses import asdict, dataclass
from datetime import datetime
from fnmatch import fnmatch
from pathlib import Path
from typing import Any

from integrity_guard.policy import Policy

CHUNK = 1 << 16  # 64 KiB: memory use stays flat even for huge files


@dataclass(frozen=True)
class FileRecord:
    sha256: str
    size: int
    mode: int
    mtime: float
    uid: int


def hash_file(path: Path) -> str:
    """SHA-256 of a file, read in chunks."""
    digest = hashlib.sha256()
    with path.open("rb") as f:
        while chunk := f.read(CHUNK):
            digest.update(chunk)
    return digest.hexdigest()


def record_for(path: Path) -> FileRecord:
    st = path.stat()
    return FileRecord(hash_file(path), st.st_size, stat.S_IMODE(st.st_mode), st.st_mtime, st.st_uid)


def is_ignored(relative: str, patterns: tuple[str, ...]) -> bool:
    """Match patterns against the path inside the watched folder and the bare file name."""
    name = relative.rsplit("/", 1)[-1]
    return any(fnmatch(relative, p) or fnmatch(name, p) for p in patterns)


def iter_files(folder: Path, ignore: tuple[str, ...] = ()) -> Iterator[Path]:
    """Regular files under the folder, sorted, without symlinks or ignored paths."""
    if not folder.is_dir():
        return
    for path in sorted(folder.rglob("*")):
        relative = path.relative_to(folder).as_posix()
        if path.is_file() and not path.is_symlink() and not is_ignored(relative, ignore):
            yield path


def scan(policy: Policy) -> dict[str, FileRecord]:
    """Record every protected file. Keys are absolute paths."""
    return {str(path): record_for(path) for rule in policy.rules for path in iter_files(rule.path, rule.ignore)}


def records_to_dict(records: dict[str, FileRecord]) -> dict[str, Any]:
    return {"version": 1, "files": {p: asdict(r) for p, r in sorted(records.items())}}


def records_from_dict(data: dict[str, Any]) -> dict[str, FileRecord]:
    return {p: FileRecord(**r) for p, r in data["files"].items()}


def save_baseline(records: dict[str, FileRecord], path: Path) -> None:
    doc = records_to_dict(records) | {"created": datetime.now().isoformat(timespec="seconds")}
    path.write_text(json.dumps(doc, indent=2), encoding="utf-8")


def load_baseline(path: Path) -> dict[str, FileRecord]:
    return records_from_dict(json.loads(path.read_text(encoding="utf-8")))

# --- tests/test_baseline.py ---
import hashlib
from pathlib import Path

from integrity_guard.baseline import CHUNK, hash_file, load_baseline, save_baseline, scan
from integrity_guard.policy import load_policy


def make_tree(tmp_path: Path) -> Path:
    (tmp_path / "etc").mkdir()
    (tmp_path / "etc/app.conf").write_text("port = 8080\n")
    (tmp_path / "etc/app.conf.swp").write_text("editor junk\n")
    (tmp_path / "etc/big.bin").write_bytes(b"x" * (CHUNK * 3 + 7))
    policy = tmp_path / "policy.toml"
    policy.write_text('[[watch]]\npath = "etc"\nignore = ["*.swp"]\n')
    return policy


def test_chunked_hash_matches_whole_file(tmp_path: Path) -> None:
    make_tree(tmp_path)
    big = tmp_path / "etc/big.bin"
    assert hash_file(big) == hashlib.sha256(big.read_bytes()).hexdigest()


def test_scan_respects_ignore_patterns(tmp_path: Path) -> None:
    records = scan(load_policy(make_tree(tmp_path)))
    names = sorted(Path(p).name for p in records)
    assert names == ["app.conf", "big.bin"]


def test_baseline_round_trip(tmp_path: Path) -> None:
    records = scan(load_policy(make_tree(tmp_path)))
    save_baseline(records, tmp_path / "baseline.json")
    assert load_baseline(tmp_path / "baseline.json") == records
