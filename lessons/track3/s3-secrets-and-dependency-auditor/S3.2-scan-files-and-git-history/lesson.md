# Scan files and git history

Scan the working tree and the full commit history, and let teams silence known, accepted findings.

## Idea

Scanning the working tree is not enough: a secret that was committed and later deleted is still in the **git history**, and anyone who clones the repository can find it. The auditor therefore scans both the current files and every commit.

For the working tree, walk the repository with `git ls-files` (so ignored files and `.git` itself are skipped) and scan each text file, skipping binaries and large generated files. For history, `git log -p` (or `git log --all -p` for every branch) produces every change as a **unified diff**; only lines starting with `+` were added in that commit, so only they need scanning. Each hunk header (`@@ -10,0 +11,2 @@`) gives the line number in the new file, so findings can point at the exact commit, file and line.

Teams need a way to accept known findings (a test key, a revoked credential) without being nagged forever. A **baseline/allowlist file** records findings by a stable **fingerprint** (a hash of rule, file and the secret itself, never the secret in clear) with a reason and an expiry date. Later scans report only new findings. Remember the remedy when a real secret is found in history: **rotate it first**; rewriting history (with `git filter-repo`) only reduces exposure, it cannot un-leak a pushed secret.

## How

- Working tree: `git ls-files -z`; skip binary files (a NUL byte in the first 8 KB).
- History: `git log --all -p --no-color --format="commit %H"`; scan only `+` lines.
- Track the current commit, file (`+++ b/...`) and line from hunk headers.
- Fingerprint = `sha256(rule + path + secret)`; allowlist entries with reason and expiry.
- On a real leak: rotate the credential, then consider cleaning history.

## Common mistakes

**Scanning only the current files.** Deleted secrets remain in history. Scan every commit.

**Allowlists that store the secret or never expire.** Use fingerprints and expiry dates.

**Rewriting history instead of rotating.** Once pushed, assume it was copied. Rotate first.

## Key points

- Scan the working tree with `git ls-files` and history with `git log -p`.
- Only added lines matter; hunk headers give line numbers.
- Fingerprinted allowlist entries with reasons and expiry.
- A leaked secret must be rotated, whatever happens to history.
