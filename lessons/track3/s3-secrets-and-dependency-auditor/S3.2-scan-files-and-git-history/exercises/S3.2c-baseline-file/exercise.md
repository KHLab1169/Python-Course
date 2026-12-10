# Baseline file

Support a baseline file of accepted findings so the tool reports only new ones.

## Hints

- A baseline is a list of findings the team has reviewed and accepted (test fixtures, revoked keys). Store a hash of each finding, never the secret itself.
- Build the fingerprint from rule, file and secret, but not the line number, so the finding stays silenced when someone adds a line above it.
- Write save_baseline, load_baseline and new_findings. A missing baseline file should mean nothing is accepted. Test that a new secret still shows up after the baseline is saved.

## Explanation

This builds on S3.2a. Baselines let a team adopt the scanner on an old repository without fixing every historical finding first, while still failing on anything new. Hashing keeps the baseline file safe to commit. Including the line number in the fingerprint is the usual mistake: every edit above a finding would bring it back.

## Checklist

- Support a baseline file of accepted findings so the tool reports only new ones
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
- pytest passes on a fresh clone
