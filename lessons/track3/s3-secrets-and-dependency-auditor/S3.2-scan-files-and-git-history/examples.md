# Examples for S3.2

## Worked example: Line numbers from a git diff hunk header

With git log -p --unified=0 every hunk header says where the added lines start in the new version of the file. Removed lines (starting with -) do not exist in the new file, so they do not advance the counter.

## Example 1: Scanning every commit of a real repository

The key was removed in the latest commit, so the working tree looks clean, yet the history scan found it in the commit that added it, with the file and line. That is exactly why the auditor must read history, and why a leaked key must be rotated rather than just deleted.

## Example 2: Fingerprints and an allowlist with expiry

Findings are identified by a fingerprint, so the allowlist never stores the secret itself. The documented example key is accepted; the dev password's acceptance has expired, so it is reported again and someone must look; the new GitHub token is reported. Expiry dates stop "temporary" exceptions from becoming permanent.
