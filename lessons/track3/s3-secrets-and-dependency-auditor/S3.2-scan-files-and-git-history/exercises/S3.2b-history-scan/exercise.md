# History scan

Scan every commit's diff with git log -p and report the commit, file and line where a secret was introduced.

Run git in one function and read its output in another, `parse_log(text)`. The text comes from `git log -p --unified=0 --format="commit %H"`. It returns a list of findings with commit (the whole hash), file and line. Paste the files with your rules and your Finding class from S3.2a too.

## Hints

- git log -p --unified=0 prints every commit with only the changed lines. Add --format=commit %H so each commit starts with a line you can recognise.
- Track three things while reading the output line by line: the current commit, the current file (from lines starting with +++ b/) and the current line number (from the @@ hunk header).
- Only lines starting with a single + are additions. Run scan_line on them, then add one to the line number. Test it by committing a secret, deleting it in a second commit, and checking the scan still reports the first commit.

## Explanation

This builds on S3.2a (rules.py, scan.py and the test fixture). Deleting a secret in a new commit does not remove it from history: anyone who clones the repository can still read it, which is why the history scan matters and why a leaked key must be rotated, not just deleted. The common parsing mistake is advancing the line counter on removed lines, which shifts every reported line number.

## Checklist

- Scan every commit's diff with git log -p and report the commit, file and line where a secret was introduced
- Each finding names the commit that introduced the secret, its file and its line
- A secret that was later deleted is still found
- pytest passes on a fresh clone
- The code is split into functions with clear names, and has no leftover debug prints
