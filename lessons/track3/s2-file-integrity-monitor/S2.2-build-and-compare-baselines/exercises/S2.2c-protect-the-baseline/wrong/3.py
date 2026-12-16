# --- src/integrity_guard/signing.py ---
"""Sign the baseline with HMAC so a changed baseline is detected, not trusted."""

from __future__ import annotations

import hashlib
import hmac
import json
import os
from collections.abc import Mapping
from pathlib import Path
from typing import Any

from integrity_guard.baseline import FileRecord, records_from_dict, records_to_dict

KEY_ENV = "INTEGRITY_GUARD_KEY"


class MissingKey(RuntimeError):
    """No signing key in the environment."""


class BaselineTampered(RuntimeError):
    """The baseline's signature does not match its contents."""


def get_key(env: Mapping[str, str] = os.environ) -> bytes:
    value = env.get(KEY_ENV, "")
    if len(value) < 16:
        raise MissingKey(f"set {KEY_ENV} to a secret of at least 16 characters")
    return value.encode()


def canonical(data: dict[str, Any]) -> bytes:
    """Same data, same bytes: sorted keys and no extra whitespace."""
    return json.dumps(data, sort_keys=True, separators=(",", ":")).encode()


def sign(data: dict[str, Any], key: bytes) -> str:
    return hmac.new(key, canonical(data), hashlib.sha256).hexdigest()


def save_signed(data: dict[str, Any], path: Path, key: bytes) -> None:
    doc = {"payload": data, "signature": sign(data, key), "key": key.decode()}
    path.write_text(json.dumps(doc, indent=2), encoding="utf-8")


def load_signed(path: Path, key: bytes) -> dict[str, Any]:
    """Load the data, refusing it if the signature does not match."""
    doc = json.loads(path.read_text(encoding="utf-8"))
    payload = doc.get("payload")
    if not isinstance(payload, dict):
        raise BaselineTampered(f"{path} has no signed payload")
    if not hmac.compare_digest(sign(payload, key), str(doc.get("signature", ""))):
        raise BaselineTampered(f"signature check failed for {path}")
    return payload


def save_signed_baseline(records: dict[str, FileRecord], path: Path, key: bytes) -> None:
    save_signed(records_to_dict(records), path, key)


def load_signed_baseline(path: Path, key: bytes) -> dict[str, FileRecord]:
    return records_from_dict(load_signed(path, key))

# --- tests/test_signing.py ---
import json
from pathlib import Path

import pytest

from integrity_guard.baseline import FileRecord
from integrity_guard.signing import BaselineTampered, MissingKey, get_key, load_signed_baseline, save_signed_baseline

KEY = b"correct horse battery staple"
RECORDS = {"/srv/etc/app.conf": FileRecord("ab" * 32, 12, 0o644, 1762221000.5, 1000)}


def test_round_trip(tmp_path: Path) -> None:
    path = tmp_path / "baseline.json"
    save_signed_baseline(RECORDS, path, KEY)
    assert load_signed_baseline(path, KEY) == RECORDS


def test_edited_baseline_is_rejected(tmp_path: Path) -> None:
    path = tmp_path / "baseline.json"
    save_signed_baseline(RECORDS, path, KEY)
    doc = json.loads(path.read_text())
    doc["payload"]["files"]["/srv/etc/app.conf"]["sha256"] = "00" * 32  # hide a change
    path.write_text(json.dumps(doc))
    with pytest.raises(BaselineTampered):
        load_signed_baseline(path, KEY)


def test_wrong_key_is_rejected(tmp_path: Path) -> None:
    path = tmp_path / "baseline.json"
    save_signed_baseline(RECORDS, path, KEY)
    with pytest.raises(BaselineTampered):
        load_signed_baseline(path, b"a different secret value")


def test_key_must_be_set_and_long_enough() -> None:
    with pytest.raises(MissingKey):
        get_key({})
    with pytest.raises(MissingKey):
        get_key({"INTEGRITY_GUARD_KEY": "short"})
    assert get_key({"INTEGRITY_GUARD_KEY": "x" * 16}) == b"x" * 16
