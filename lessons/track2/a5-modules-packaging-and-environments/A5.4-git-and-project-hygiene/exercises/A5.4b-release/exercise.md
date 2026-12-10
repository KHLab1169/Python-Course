# Release

Tag v0.1.0 and write release notes. Practise a feature branch and a pull request on your own repo.

## Hints

- An annotated tag (git tag -a v0.1.0 -m ...) stores who tagged and when; push tags explicitly with git push --tags or git push origin v0.1.0.
- Semantic versioning: MAJOR.MINOR.PATCH. Bump PATCH for fixes, MINOR for new features, MAJOR for breaking changes.
- For the pull request: git switch -c feature/x, commit, git push -u origin feature/x, then open the PR on GitHub or with gh pr create.

## Explanation

The tag marks exactly which commit is v0.1.0, so anyone can check it out or install it later. Working on a branch keeps main releasable while a change is reviewed, even when you are the only reviewer. A squash merge turns the branch into one commit on main with a clean message.

## Checklist

- Tag v0.1.0 and write release notes
- Practise a feature branch and a pull request on your own repo
