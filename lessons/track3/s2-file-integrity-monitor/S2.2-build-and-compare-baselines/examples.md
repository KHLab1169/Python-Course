# Examples for S2.2

## Worked example: Chunked hashing and constant-time comparison

Hashing in chunks gives the same digest as hashing the whole file while keeping memory flat. hmac.compare_digest compares signatures without leaking where they differ.

## Example 1: Scan, save a baseline, change things, compare

One comparison caught all four kinds of change: the edited SSH config (new hash), loosened permissions on sudoers, the deleted motd and the unexpected new script. Set operations on the path names give additions and deletions directly; field comparisons give the rest.

## Example 2: Chunked hashing, and signing the baseline

Reading 64 KiB at a time hashed a 50 MB file without loading it, and matched `file_digest`. An HMAC signature computed with a key kept off the host lets the monitor detect a baseline someone edited to hide their change; `compare_digest` checks it in constant time.
