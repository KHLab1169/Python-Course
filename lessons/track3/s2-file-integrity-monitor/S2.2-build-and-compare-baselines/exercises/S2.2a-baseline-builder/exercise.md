# Baseline builder

Walk the watched folders, hash each file with SHA-256 in chunks, record size, mode and modification time, and save the baseline as JSON.

## Hints

- Read the file in 64 KiB chunks in a while loop with the walrus operator and feed each chunk to hashlib.sha256().
- Store size, permission bits (stat.S_IMODE), modification time and owner alongside the hash in a frozen dataclass.
- Walk each folder with rglob in sorted order, skip symlinks and ignored patterns, and key the results by absolute path.

## Explanation

Sorted traversal and sorted JSON keys make the baseline deterministic, so diffs between baselines are readable. Skipping symlinks avoids following links out of the protected folder. Matching ignore patterns against both the relative path and the bare name lets users write either cache/* or *.swp. Reading whole files with read_bytes() is the common mistake that falls over on large files.

## Checklist

- Walk the watched folders, hash each file with SHA-256 in chunks, record size, mode and modification time, and save the baseline as JSON
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
- pytest passes on a fresh clone
