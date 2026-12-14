# Triage the findings

Save the worked example's paste.py with a requirements.txt pinning flask==3.1.0, then run Bandit, Ruff's S rules, detect-secrets and pip-audit on it, and read every route yourself. Write a triage report in a text file: one entry per problem with where it is, which tool found it (or "review" if none did), whether it's real, what an attacker could do with it, the fix, and a priority. End with the order you'll fix them in and why.

## Hints

- Follow each request value: title, body, q, next, paste_id, and the owner and prefs cookies. Where does each one end up?
- Try the attacks with the test client before you write them down: a title of {{ 7*7 }}, a search for ' OR '1'='1, next=//evil.example.
- Some Bandit findings are reminders (imports); say so rather than leaving them out.
- Priority is about impact and ease: what can someone do with no account and one request?

## Explanation

The scanners find the injection-shaped problems quickly, but the template built from the title, the open redirect and the missing ownership check on delete produce no finding at all, and the template injection is one of the worst problems in the app. Ordering by what an anonymous attacker can do in one request puts code execution and data access first, and hardening such as cookie flags last.

## Checklist

- Every tool was run and every finding is in the report
- Problems no tool found are in the report, marked "review"
- Each entry: location, source, real or not, impact, fix, priority
- A fix order with reasons
