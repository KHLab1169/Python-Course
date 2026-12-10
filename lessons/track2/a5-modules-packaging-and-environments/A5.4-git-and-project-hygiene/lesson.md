# Git and project hygiene

Commits, branches, pull requests, .gitignore, licences and semantic versioning.

## Idea

**Git** records snapshots of your project called **commits**, each with a message, an author and a pointer to its parent, so you can see what changed, when and why, and go back to any point. The everyday loop is: edit, `git status` to see what changed, `git add` to **stage** the changes for the next commit, `git commit -m "..."` to record them. Small commits with clear messages ("Validate tip percentage", not "stuff") make history useful.

**Branches** are cheap movable labels for lines of work. Start a branch for each feature or fix (`git switch -c feature/rounding`), commit there, then **merge** it back into `main`. On GitHub or GitLab, the merge usually happens through a **pull request**: others review the diff, CI runs the tests, and only then does it reach main.

Project hygiene goes beyond commits. A `.gitignore` keeps environments, caches and build output out of the repository. A **licence** file tells others what they may do with your code (MIT is common for small open-source projects; without one, nobody may legally reuse it). **Semantic versioning** (MAJOR.MINOR.PATCH) tells users what an upgrade means: patch for fixes, minor for new backwards-compatible features, major for breaking changes. Tag releases with `git tag v1.2.0`.

## How

- Loop: `git status`, `git diff`, `git add <files>`, `git commit -m "Imperative summary"`.
- `git log --oneline --graph` shows history; `git show <commit>` one change.
- Branches: `git switch -c name`, `git switch main`, `git merge name`; push and open a pull request.
- `.gitignore`: `.venv/`, `__pycache__/`, `dist/`, `*.pyc`, `.env`.
- Add `LICENSE` and `README.md` early.
- SemVer: bump PATCH for fixes, MINOR for features, MAJOR for breaking changes; `git tag -a v0.1.0 -m "..."`.

## Common mistakes

**Committing secrets, environments or build output.** Add a `.gitignore` before the first commit; never commit `.env` files.

**Huge commits with vague messages.** Commit small, coherent changes with imperative summaries.

**Breaking changes in a minor release.** Users who trusted SemVer get broken builds. Bump MAJOR.

## Key points

- Edit → status → add → commit, with small clear commits.
- One branch per feature; merge through reviewed pull requests.
- `.gitignore`, a licence and a README from the start.
- Semantic versioning tells users what an upgrade means; tag releases.
