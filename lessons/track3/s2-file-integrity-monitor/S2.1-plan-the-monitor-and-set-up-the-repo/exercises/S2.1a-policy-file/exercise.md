# Policy file

Design a TOML policy listing folders to watch, glob patterns to ignore, and which attributes to check for each folder.

## Hints

- Model the file with two frozen dataclasses: one WatchRule per folder and a Policy holding the rules and the baseline path.
- Resolve every relative path from the policy file's own folder, not from the current directory, so the tool works from anywhere.
- Validate as you load: no [[watch]] entries, a missing path, an unknown check or a bad priority each raise PolicyError with a clear message.

## Explanation

Failing early with a specific message is the difference between a tool people trust and one they abandon. rule_for() picks the most specific folder, so a high-priority subfolder can sit inside a normal one. Path.is_relative_to does the containment check without string tricks. A common mistake is resolving paths against the working directory, which breaks when the tool runs from cron.

## Checklist

- Design a TOML policy listing folders to watch, glob patterns to ignore, and which attributes to check for each folder
- Relative paths are resolved from the policy file's folder, not from where you run it
- An unknown attribute or a missing folder gives an error naming the setting
- pytest passes on a fresh clone
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
