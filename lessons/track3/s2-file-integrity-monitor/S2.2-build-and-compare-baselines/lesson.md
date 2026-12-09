# Build and compare baselines

Hash files in chunks, record metadata, save a baseline, and compare a fresh scan against it.

## Idea

The core of the monitor is two operations: **build a baseline** (scan the protected files and record each one's hash and metadata) and **compare** a fresh scan against it. The baseline is a JSON file mapping each path to its SHA-256 digest, size, mode, owner and modification time.

Hash files **in chunks** (`while chunk := f.read(65536): h.update(chunk)`), so a multi-gigabyte file never has to fit in memory; Python 3.11+ offers `hashlib.file_digest(f, "sha256")` that does this for you. Use SHA-256 (MD5 and SHA-1 are broken for integrity purposes). Handle files that cannot be read (permissions) or vanish mid-scan by recording an error instead of crashing.

Comparing two scans is set arithmetic on the paths: in the new scan but not the baseline → **added**; in the baseline but not the new scan → **deleted**; in both → compare fields and report which changed: **content** (hash), **mode**, **owner**. Report each change with the old and new values. When comparing secret-derived values such as HMACs, use `hmac.compare_digest`, which takes the same time whatever the input, so timing cannot leak information. The baseline itself is a target: store it somewhere the monitored host cannot silently modify, or sign it with an HMAC.

## How

- Walk with `Path.rglob("*")`, skipping excluded paths and non-files.
- `hashlib.file_digest(f, "sha256").hexdigest()` (or a chunked loop).
- Record `{"sha256", "size", "mode", "uid", "mtime"}` per path; save JSON sorted by path.
- Compare: added = new − old, deleted = old − new, changed = fields that differ.
- Protect the baseline: read-only storage elsewhere, or an HMAC signature checked with `compare_digest`.

## Common mistakes

**Reading whole files to hash them.** Large files exhaust memory. Hash in chunks.

**MD5 or SHA-1 for integrity.** Both have practical collisions. Use SHA-256.

**Leaving the baseline writable by whoever you are watching.** Store it elsewhere or sign it.

## Key points

- Baseline = path → hash and metadata, saved as sorted JSON.
- Hash in chunks with SHA-256 (`hashlib.file_digest`).
- Compare with set operations plus per-field checks.
- Protect the baseline: separate storage or an HMAC with `compare_digest`.
