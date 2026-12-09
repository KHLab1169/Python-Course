# Git and GitHub for portfolio work

Commits that tell a story, feature branches and pull requests, .gitignore, tags and releases, and Conventional Commit messages that tools and reviewers can read.

## Idea

To a hiring manager, your Git history is part of your portfolio. They open the commits and pull requests to see how you work: small, focused commits with messages that explain why, work done on branches and merged through reviewed pull requests, and tagged releases someone can actually install. A single commit called "final version" with 3,000 changed lines tells them the opposite.

**Conventional Commits** is a widely used message format: a type (`feat`, `fix`, `docs`, `test`, `refactor`, `ci`...), an optional scope in brackets, an optional `!` for breaking changes, a colon and a short summary, then a blank line and a body explaining why. Tools read it to generate changelogs and decide version numbers, and reviewers read it to understand the history at a glance. A **commit-msg hook** (or a CI check) can enforce it automatically.

The everyday flow is the same in every team: create a branch for one change, commit in small steps, push, open a pull request whose description says what changed, why and how it was tested, let CI run, merge, and delete the branch. A **.gitignore** keeps caches, virtual environments, build output and secrets out of the repository, and a **tag** such as `v0.1.0` marks the exact commit of a release.

## How

- `git switch -c feature/name` for each change; small commits; push and open a pull request.
- Messages: `type(scope): summary` (lower case, no full stop, 72 characters max), blank line, body explaining why.
- Pull request description: what, why, how it was tested, screenshots if visual.
- `.gitignore`: `__pycache__/`, `.venv/`, `.pytest_cache/`, `.env`, `dist/`, build output.
- Releases: `git tag -a v0.1.0 -m "First release"`, `git push --tags`, then a GitHub release with notes.

## Common mistakes

**One giant commit per project.** Reviewers cannot follow it. Commit each logical step with a message that says why.

**Committing secrets or `.venv/`.** Add the `.gitignore` before the first commit; a leaked key must be rotated, not just deleted.

**Pull requests with no description.** Say what changed, why, and how you tested it.

## Key points

- Your history, pull requests and releases are part of your portfolio.
- Conventional Commits make history readable by people and tools.
- Branch, small commits, pull request, review, merge, tag.
- A `.gitignore` from day one keeps the repository clean.
