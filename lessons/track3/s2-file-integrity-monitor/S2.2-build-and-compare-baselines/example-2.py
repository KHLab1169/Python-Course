import hashlib
import hmac
import json
from pathlib import Path

big = Path("big.bin")
with open(big, "wb") as f:
    for i in range(50):
        f.write(bytes([i % 256]) * 1_000_000)          # 50 MB, written in pieces

h = hashlib.sha256()
with open(big, "rb") as f:
    while chunk := f.read(1 << 16):                    # 64 KiB at a time: memory stays small
        h.update(chunk)
with open(big, "rb") as f:
    same = hashlib.file_digest(f, "sha256").hexdigest() == h.hexdigest()
print("chunked digest matches file_digest:", same)

KEY = b"kept-off-the-monitored-host"
baseline = json.dumps({"sshd_config": "9f86d0..."}, sort_keys=True).encode()
signature = hmac.new(KEY, baseline, "sha256").hexdigest()

tampered = baseline.replace(b"9f86d0", b"000000")
for label, data in [("original", baseline), ("tampered", tampered)]:
    ok = hmac.compare_digest(hmac.new(KEY, data, "sha256").hexdigest(), signature)
    print(f"{label} baseline signature valid: {ok}")