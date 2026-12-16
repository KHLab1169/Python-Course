# Compare scans

Compare a new scan with the baseline and report added, removed and modified files, saying which attribute changed.

Write `compare(baseline, current, checks_for)`. Both scans are dictionaries from path to a record with sha256, size, mode, mtime and uid, and checks_for(path) gives the names of the attributes to compare for that path. It returns a list of objects with path, kind ("added", "removed" or "modified") and attributes (what changed).

## Hints

- Walk the union of baseline and current paths in sorted order: missing on one side means added or removed.
- For files on both sides, compare only the attributes the matching watch rule asks for.
- Return small Change objects with a describe() method, so the CLI, reports and webhooks share one wording.

## Explanation

Taking the attribute list from the policy means a web folder can ignore permission changes while /etc does not, which keeps noise down. Passing checks_for as a function keeps compare() independent of the policy format, so it is trivial to test. A common mistake is comparing mtime by default: it changes on harmless touches and floods the report.

## Checklist

- Compare a new scan with the baseline and report added, removed and modified files, saying which attribute changed
- Only the attributes the policy lists for that folder are compared
- Each change says what changed, such as the mode or the content
- pytest passes on a fresh clone
- The code is split into functions with clear names, and has no leftover debug prints
