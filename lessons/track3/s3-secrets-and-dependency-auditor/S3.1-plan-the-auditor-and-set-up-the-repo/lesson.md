# Plan the auditor and set up the repo

Learn what leaked credentials tend to look like, why random-looking strings have high entropy, and how to keep false positives low.

## Idea

The third security project is a **secrets and dependency auditor**: it scans code for leaked credentials (API keys, tokens, private keys, passwords in config) and checks dependencies for known vulnerabilities. Leaked secrets are one of the most common causes of real breaches, because once pushed to a public repository they are harvested by bots within minutes.

There are two complementary detection techniques. **Pattern matching** finds credentials with a known format: AWS access keys start with `AKIA` followed by 16 uppercase letters or digits, GitHub tokens with `ghp_`, Slack tokens with `xox`, private keys with `-----BEGIN ... PRIVATE KEY-----`. Patterns are precise but only find what you anticipated. **Entropy** finds unknown formats: a randomly generated secret looks random, so its characters are spread evenly and its **Shannon entropy** (bits of information per character) is high, around 4–6 for base64-like strings versus 2–3.5 for English words and code.

The hard part is keeping **false positives** low, because a tool that cries wolf gets switched off. Combine signals: require high entropy and a suspicious context (a variable named like `key`, `token`, `secret` or `password`), skip test fixtures and lock files, ignore obvious placeholders (`changeme`, `xxxx`, `<your-key>`), and always **mask** secrets in reports.

## How

- Known formats: compiled regexes per provider (AWS, GitHub, Slack, Stripe, private key headers).
- Entropy: `-sum(p * log2(p))` over character frequencies; flag tokens ≥ 20 characters with entropy above ~4.0.
- Context: an assignment to a name containing key/token/secret/password raises confidence.
- Skip placeholders and known non-secret files; allow inline ignores.
- Mask findings: show the first 4 characters and the length only.

## Common mistakes

**Printing full secrets in reports.** The report becomes a leak. Mask them.

**Entropy alone.** Hashes, UUIDs and minified code flood the results. Combine with context and patterns.

**No way to silence accepted findings.** Teams disable the tool instead. Support ignores.

## Key points

- Patterns catch known credential formats; entropy catches unknown random-looking secrets.
- Combine signals with context to keep false positives low.
- Skip placeholders, support explicit ignores.
- Always mask secrets in output.
