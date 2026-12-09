# Working in a shared repository: branches, pull requests and code review

Work in short-lived branches, write commit messages and pull requests other people can review, give and receive review comments well, and resolve a merge conflict.

## Idea

Software is written by teams, and the shared repository is where the teamwork happens. The common flow is **trunk-based with short-lived branches**: update `main`, create a branch for one small change, commit, push, and open a **pull request** (PR). CI runs the tests, a colleague reviews, and the branch is merged and deleted, ideally within a day or two. Small PRs (under a few hundred lines) are reviewed faster and more carefully, conflict less, and are easy to revert.

A good **commit message** has a short subject in the imperative ("fix tip rounding"), a blank line, and a body that explains why. Many teams use **Conventional Commits** (`feat:`, `fix:`, `docs:`) so tools can build changelogs and pick version numbers. A good **PR description** says what changed, why, how it was tested and what the reviewer should look at. Keeping your branch current with `git rebase main` or `git merge main` surfaces **conflicts** early; a conflict just means both sides edited the same lines, and you resolve it by choosing the right result, running the tests and continuing.

**Code review** is the team's main quality and learning tool. As a reviewer, check correctness and tests first, then readability; ask questions instead of giving orders, say how serious each comment is (blocking, suggestion, nit), and mention what is good. As an author, review your own diff first, keep the change focused, and treat comments as being about the code. Protected branches, required reviews and required CI checks turn these habits into rules.

## How

- One small change per branch; open a PR early; merge within days.
- Subject line: imperative, 72 characters or fewer, no full stop; then a blank line and the why.
- `git fetch`, then `git rebase origin/main` (or merge) to stay current; resolve conflicts, run tests, continue.
- Review: correctness, tests, readability; label comments blocking, suggestion or nit.
- Protect main: required review and green CI before merge.

## Common mistakes

**Huge pull requests.** Reviewers skim them and bugs get through.

**Commit messages like "fix" or "wip".** Nobody, including you, can use the history later.

**`git push --force` on a shared branch.** It can delete a colleague's work; use `--force-with-lease`, and never on main.

**Taking review personally, or reviewing the person.** Comments are about the code.

## Key points

- Small branches, small PRs, merged quickly.
- Messages explain what and why.
- Conflicts mean two edits to the same lines; resolve, test, continue.
- Review for correctness and tests first, and label how serious each comment is.
