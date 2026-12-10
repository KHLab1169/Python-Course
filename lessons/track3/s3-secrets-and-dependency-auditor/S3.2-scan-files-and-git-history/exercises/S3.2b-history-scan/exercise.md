# History scan

Scan every commit's diff with git log -p and report the commit, file and line where a secret was introduced.

## Hints

- git log -p --unified=0 prints every commit with only the changed lines. Add --format=commit %H so each commit starts with a line you can recognise.
- Track three things while reading the output line by line: the current commit, the current file (from lines starting with +++ b/) and the current line number (from the @@ hunk header).
- Only lines starting with a single + are additions. Run scan_line on them, then add one to the line number. Test it by committing a secret, deleting it in a second commit, and checking the scan still reports the first commit.

## Explanation

This builds on S3.2a (rules.py, scan.py and the test fixture). Deleting a secret in a new commit does not remove it from history: anyone who clones the repository can still read it, which is why the history scan matters and why a leaked key must be rotated, not just deleted. The common parsing mistake is advancing the line counter on removed lines, which shifts every reported line number.

## Checklist

- Scan every commit's diff with git log -p and report the commit, file and line where a secret was introduced
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
- pytest passes on a fresh clone
