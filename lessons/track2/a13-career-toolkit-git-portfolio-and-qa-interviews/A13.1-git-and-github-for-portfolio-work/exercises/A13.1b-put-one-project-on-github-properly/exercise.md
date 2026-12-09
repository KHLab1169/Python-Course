# Put one project on GitHub properly

Pick one of your course projects and publish it the way a reviewer expects: a .gitignore that keeps caches, virtual environments and secrets out; a README; work done on a feature branch and merged through a pull request with a description; and a tag v0.1.0 with a GitHub release. Write the repository link and what each step taught you in your notes.

## Hints

- Start with a .gitignore from GitHub's Python template, then add anything specific: .env, data folders, editor settings.
- Do the work on a branch (git switch -c feature/readme), push it, and open the pull request on GitHub with a description of what, why and how it was tested.
- After merging, tag the merge commit (git tag -a v0.1.0 -m "First release"; git push --tags) and create a release from the tag with short notes.

## Explanation

A clean history is part of the portfolio: reviewers open the commits and pull requests, not just the code.

## Checklist

- The repository has a .gitignore and no caches, virtual environments or secrets are committed
- Work happened on a branch and was merged through a pull request with a description
- A tag v0.1.0 exists with a GitHub release and short notes
- Commit messages follow type: summary and explain why where it is not obvious
