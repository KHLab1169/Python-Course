# --- README.md ---
# integrity-guard

Detects unexpected changes to important files on **your own** machines. It records a
signed baseline of hashes and file attributes, then reports anything added, removed or
modified. Think of it as a small, readable version of Tripwire or AIDE.

![CI](https://github.com/YOUR-USER/integrity-guard/actions/workflows/ci.yml/badge.svg)

## Quick start

```bash
pip install "integrity-guard[watch] @ git+https://github.com/YOUR-USER/integrity-guard"
export INTEGRITY_GUARD_KEY="$(python -c 'import secrets; print(secrets.token_hex(32))')"
integrity-guard init                 # record the baseline
integrity-guard check --report report.md
integrity-guard watch                # react to changes as they happen
```

```text
modified (sha256, size): /home/noor/integrity-guard/sample_protected/etc/app.conf
1 change(s) in 3 baseline files
```

Exit codes: `0` no changes, `1` changes found, `2` error (bad policy, missing key, tampered baseline).

## Policy

```toml
baseline = "baseline.json"

[[watch]]
path = "/etc/nginx"
priority = "high"            # high-priority changes also go to the webhook
checks = ["sha256", "size", "mode", "uid"]
ignore = ["*.swp"]
```

## How it works

```mermaid
flowchart LR
    P[policy.toml] --> S[scan: SHA-256 in 64 KiB chunks + metadata]
    S --> B[(baseline.json, HMAC-signed)]
    S --> C[compare]
    B --> C
    C --> R[Markdown report]
    C --> W[Webhook for high-priority folders]
    F[watchdog events] --> D[debounce] --> C
```

## Threat model

- **Detects:** edits, additions, deletions and permission or owner changes in watched folders,
  and edits to the baseline itself (HMAC signature check).
- **Does not protect against:** someone who has the signing key, or who controls the machine
  while the tool runs. Keep the key out of the watched folders and, ideally, off the machine
  (for example in CI secrets or a password manager).

## Testing

`pytest -q` covers hashing, comparison, signing, debouncing, a live watchdog test and
end-to-end CLI runs, including a tampered baseline. CI runs on Ubuntu and macOS.

## License

MIT

# --- CV bullets ---
# - Built integrity-guard, a Python file integrity monitor that hashes protected folders,
#   stores an HMAC-signed baseline and reports added, removed and modified files with
#   attribute-level detail; [N] pytest tests, CI on Linux and macOS.
# - Added real-time monitoring with watchdog and debouncing, Markdown reports and webhook
#   alerts for high-priority folders, detecting test changes within [X] seconds.