# Working-tree scan

Walk the repository, skip binary files and paths in .gitignore, and report file, line and rule for each finding with the secret masked.

Scan one file with `scan_file(path, root)`. It returns a list of findings with file (the path from the root), line and rule; printing a finding shows the secret masked. Paste your rules.py from S3.1 too.

## Hints

- Let git decide which files matter: git ls-files --cached --others --exclude-standard lists tracked and untracked files while honouring .gitignore. Fall back to Path.rglob when the folder is not a repository.
- Treat a file as binary when its first kilobyte contains a zero byte, and skip it. Open text files with errors='replace' so one bad byte never stops the scan.
- Return Finding objects (file, line, rule, secret) and give them a masked property. Put the rules from S3.1 in their own module so the history scan can reuse scan_line.

## Explanation

Asking git for the file list means .gitignore, nested ignore files and global excludes all work without you reimplementing them. Binary files are skipped by the zero-byte check, which is what git itself uses. A frequent mistake is printing the raw secret in the report; the masked property keeps CI logs safe.

## Checklist

- Walk the repository, skip binary files and paths in .gitignore, and report file, line and rule for each finding with the secret masked
- Files ignored by git and binary files are skipped
- The report shows file, line and rule with the secret masked, never in full
- pytest passes on a fresh clone
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
