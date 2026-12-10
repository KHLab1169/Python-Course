# Plan the detector and set up the repo

Decide which suspicious patterns you will flag in your own logs, collect sample logs, and create a clean repository with a src layout, pyproject.toml, a README skeleton and a first passing test.

## Idea

This portfolio project is a **log-based intrusion detector** for your own servers, in the spirit of Fail2ban: it reads authentication and web logs, spots suspicious patterns and raises alerts. It is defensive security work that hiring managers recognise immediately, and it exercises parsing, time windows, configuration, testing and packaging.

Planning starts with **what to flag**. Pick a few patterns you can describe precisely and that matter on a real machine: many failed SSH logins from one IP in a short window (brute force), logins attempted for many different usernames from one IP (user enumeration), a successful login right after a burst of failures (a guess that worked), and in web logs, requests for paths like `/wp-admin` or `/.env` on a site that has neither (scanners). For each, write the rule in one sentence with its threshold: "5 failures from one IP within 60 seconds".

Then collect **sample logs**: lines from your own `/var/log/auth.log` (anonymise addresses), plus hand-written lines that trigger each rule and lines that should not trigger anything. These become your test fixtures. Finally, set up a clean repository from day one: src layout, `pyproject.toml`, a README skeleton stating the rules, and a first passing test, so CI can run from the first commit.

## How

- Write each rule as one sentence with a threshold and a time window.
- Collect real and synthetic sample lines; include negatives that must not alert.
- Anonymise real logs: replace IPs with documentation ranges (203.0.113.x, 198.51.100.x).
- Repository: `src/intrusion_watch/`, `tests/`, `tests/data/`, `pyproject.toml`, README, LICENSE.
- First test: parsing one known line gives the expected fields.

## Common mistakes

**Vague rules** like "detect attacks". Write precise rules with thresholds and windows.

**Only positive samples.** Without negatives you cannot measure false positives.

**Committing real IP addresses or usernames.** Anonymise sample logs.

## Key points

- Choose a few precise rules with thresholds and time windows.
- Collect sample logs, including lines that must not alert.
- Set up the repository, README and a first test from day one.
- The rules table doubles as specification and test plan.
