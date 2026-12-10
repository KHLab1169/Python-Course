import hashlib
import hmac
import tempfile
from pathlib import Path

path = Path(tempfile.mkdtemp()) / "data.bin"
path.write_bytes(b"homelab " * 100_000)  # about 800 KB

digest = hashlib.sha256()
with path.open("rb") as f:
    while chunk := f.read(65536):  # 64 KiB at a time, never the whole file in memory
        digest.update(chunk)
print("chunked:", digest.hexdigest()[:16])
print("whole:  ", hashlib.sha256(path.read_bytes()).hexdigest()[:16])

key = b"a secret only the monitor knows"
signature = hmac.new(key, b'{"files": 3}', hashlib.sha256).hexdigest()
forged = hmac.new(key, b'{"files": 2}', hashlib.sha256).hexdigest()
# compare_digest takes the same time whether the first or last character differs
print("signature still valid:", hmac.compare_digest(signature, forged))