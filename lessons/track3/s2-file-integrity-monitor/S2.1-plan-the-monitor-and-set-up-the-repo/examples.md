# Examples for S2.1

## Worked example: Read a TOML policy with tomllib

[[watch]] blocks become a list of dictionaries, so adding a folder is just another block. Using .get() with a default keeps optional keys optional.

## Example 1: A validated TOML policy and exclusion matching

`tomllib` parses the policy into dictionaries, and defaults are filled in for optional keys. Exclusion patterns are matched against both the path relative to the watched folder and the bare file name, so `*.pyc` and `logs/*` behave as a reader would expect.

## Example 2: Which metadata reveals which kind of change

Permission changes show up in the mode, but the content edit kept the same size, and the timestamp was set back to hide it, so size and modification time saw nothing. That is why integrity monitors hash file contents: an attacker can fake metadata, not a SHA-256.
