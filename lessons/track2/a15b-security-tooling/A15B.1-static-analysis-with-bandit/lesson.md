# Static analysis with Bandit

Scan Python code for common security mistakes with Bandit, read what each finding means, fix the real problems, and silence a false alarm only with a reason that a reviewer can check.

## Idea

**Static analysis** reads code without running it and looks for known dangerous patterns. **Bandit** is the standard security scanner for Python: `bandit -r src` walks every file and reports calls such as `subprocess.run(..., shell=True)`, SQL built from strings, `yaml.load` without a safe loader, `pickle.loads`, weak hashes, and passwords written into the code. It's a `pip install` away and runs in seconds, so it belongs on every commit.

**Each finding has three parts.** A **test id** such as B602 says which rule fired (each id has a page in Bandit's documentation explaining the risk and the fix). **Severity** says how bad it would be if it's real; **confidence** says how sure Bandit is that it is. A HIGH/HIGH finding like `shell=True` with a value from outside is almost always a real problem; a LOW finding like "this file imports subprocess" is a reminder to look, not a bug.

**Fix the pattern, not the warning.** Most findings have a well-known safe form: pass a list of arguments to `subprocess.run` and drop `shell=True`; put `?` placeholders in SQL and pass the values separately (A10.2); use `yaml.safe_load`; store data as JSON instead of pickle; read secrets from the environment. The safe form is usually no longer than the unsafe one.

**False alarms get a reason.** Bandit can't know that a value is a constant, or that `random` is only shuffling a quiz. Mark a reviewed line with `# nosec B311`, naming the exact test id so other problems on the same line are still reported, and put the reason in a comment on the line above: Bandit reads every word after `nosec` as a rule id, and warns about the ones it doesn't know. Rules you never want, such as B101 (assert) in test files, go in the configuration (`[tool.bandit]` in `pyproject.toml`, or `-s B101`) instead of a comment on every line.

**Bandit has limits.** It sees patterns, not data flow: it flags every f-string SQL query, even one built from constants, and it can't tell that a value came from a visitor three functions earlier. It also only knows the secret names it looks for: in the worked example it finds `password = "hunter2"` but not `API_KEY = "demo_..."`. That's why the next lessons add dependency and secret scanners, and why code review still matters.

## How

- `pip install bandit`; `bandit -r src` scans a folder; `bandit app.py` one file.
- `-q` hides the banner; `-f custom --msg-template "{relpath}:{line}: {test_id} [{severity}/{confidence}] {msg}"` gives one line per finding.
- `-l` / `-ll` / `-lll` report only LOW+, MEDIUM+ or HIGH severity; `-i` / `-ii` / `-iii` the same for confidence.
- The exit code is 1 when anything is reported, so a CI step fails on findings.
- `# nosec B602` at the end of a reviewed line, the reason in a comment above it; `[tool.bandit] skips = ["B101"]` in `pyproject.toml` with `bandit -c pyproject.toml`.
- Ruff has Bandit's rules too, as the `S` rules (`ruff check --select S`), handy in the editor.

## Common mistakes

**A bare `# nosec`.** It silences every rule on that line, including ones added later. Name the test id, and give the reason on the line above.

**Switching off a rule because it's noisy.** B608 fires on every SQL f-string, and that's the point: write all SQL with placeholders and it goes quiet.

**Treating a clean scan as "secure".** Bandit finds known patterns in your code. It knows nothing about your dependencies, your secrets in other files, or a missing ownership check.

**Scanning only `src/`.** Scripts, notebooks exported to `.py`, and deployment helpers run with the same permissions. Scan everything that runs; skip only tests' asserts.

## Key points

- Bandit reports known dangerous patterns, each with a test id, severity and confidence.
- Fix with the safe pattern: argument lists, SQL placeholders, `safe_load`, JSON, environment variables.
- Silence a reviewed false alarm with `# nosec <id>` and a reason; configure rules you never want.
- A clean scan is a floor, not a proof of security.
