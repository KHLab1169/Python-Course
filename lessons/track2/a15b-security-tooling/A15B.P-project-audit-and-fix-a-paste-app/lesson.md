# Project: audit and fix a paste app

Audit a small Flask app the way a security reviewer would: run every tool from this chapter, read the code for what the tools can't see, write a triage report, fix each problem with a test that proves the attack no longer works, and wire the checks into pre-commit and CI so the problems can't come back.

## Idea

**The app.** The worked example is a tiny paste service: people post a title and some text, get an address for the paste, can search titles, and can delete their own pastes (the app remembers who you are with an `owner` cookie). Its tests pass and it works. It also has at least nine security problems, from the kind every scanner finds to the kind none does.

**Tools first, then reading.** Run Bandit, Ruff's `S` rules, detect-secrets and pip-audit, and note every finding. Then read every route asking the questions from A10A.4 and this chapter: where does visitor input go (SQL, templates, redirects, cookies)? Who may do this? What happens with a value nobody expected? The problems the tools miss are usually the worst ones: here, a template built from the visitor's title, a redirect to anywhere, and a delete with no ownership check.

**Triage.** For each finding decide: is it real or a false positive, how bad is it (what could an attacker do, and how easily), and what's the fix. Order the fixes by risk, not by how easy they are. A report like this is what a security review hands to a team, and what an interviewer for a QA or security role will ask you to talk through.

**Every fix gets an attack test.** A fix without a test is a fix that can be undone by the next refactor. For each problem, write the test that performs the attack (a title with `{{ 7*7 }}`, a search with `' OR '1'='1`, `next=//evil.example`, a delete with someone else's cookie) and checks that it fails. Run the tests before the fix to see them fail, then after to see them pass.

**Then make it stick.** Add the pre-commit hooks and the security workflow, so the next problem of each kind is caught before review.

## How

- Run: `bandit -r .`, `ruff check --select S .`, `detect-secrets scan`, `pip-audit -r requirements.txt`.
- Read each route: input → where it ends up; who may call it; what an unexpected value does.
- Report: one entry per problem with location, real or false positive, impact, fix, and priority.
- Fix in priority order; one attack test per problem, seen failing first.
- Finish with pre-commit and a security workflow.

## Common mistakes

**Stopping when the scanners are clean.** In this app, three of the worst problems produce no finding at all.

**Fixing without a failing test first.** If the test passed before the fix, it doesn't test the attack.

**Escaping in the wrong place.** Building the template from a string and escaping the title by hand is still building templates from strings. Use a constant template and pass values in.

**Trusting a cookie value as identity.** The `owner` cookie is only as strong as it is unguessable: random from `secrets`, long, `HttpOnly`, and compared on every change.

## Key points

- Tools find patterns; reading finds logic flaws. Do both.
- Triage by real risk; report location, impact, fix and priority.
- One attack test per fix, seen failing before the fix.
- Make it stick with hooks and CI.
