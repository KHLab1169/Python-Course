# Plan the monitor and set up the repo

Decide which folders to protect, what counts as a change (content, permissions, owner, new or deleted files), and set up the repository.

## Idea

The second security project is a **file integrity monitor** (FIM), like a small Tripwire or AIDE: it records the state of protected files, then detects any change, addition or deletion. Integrity monitoring is a standard control in security frameworks (PCI DSS, CIS benchmarks), because attackers who gain access usually modify something: a config file, a binary, an authorised SSH key.

Planning means deciding **what to protect** and **what counts as a change**. Good candidates are configuration (`/etc/ssh/sshd_config`, `/etc/sudoers`, web server configs), startup scripts, `~/.ssh/authorized_keys`, and your own application's code. For each file, a change can be in its **content** (detected by a cryptographic hash), its **permissions**, its **owner**, or its existence (new or deleted files). Some paths change legitimately and constantly (logs, caches, `.pyc` files), so a policy needs **exclusions**.

Write the policy as a TOML file: the paths to watch, whether to recurse, the exclusion patterns, and where the baseline is stored. Reading it with `tomllib` and validating it at start-up gives clear errors for typos. Set up the repository as before: src layout, tests from the first day, README with the threat model ("what this detects, what it does not").

## How

- List protected paths and why each matters.
- Change types: content (hash), mode, owner, new file, deleted file.
- Exclusions with glob patterns (`*.log`, `__pycache__/*`).
- Policy in TOML: `[[watch]]` entries with `path`, `recursive`, `exclude`.
- README threat model: what it detects, what it cannot (an attacker with root can also edit the baseline).

## Common mistakes

**Watching everything.** Logs and caches drown real changes in noise. Choose paths and exclusions deliberately.

**Trusting size and modification time.** Both can be faked. Hash the content.

**No stated threat model.** Readers overestimate what the tool protects against.

## Key points

- A FIM detects content, permission, owner, new and deleted changes.
- Choose protected paths with reasons; exclude noisy ones.
- A validated TOML policy describes what to watch.
- Hash contents: metadata can be forged.
