# Examples for A13.1

## Worked example: A commit-msg hook in Python

Git runs the commit-msg hook with the path of the message file and refuses the commit if the hook exits with a non-zero status. A few lines of Python enforce the convention for every commit, so the history stays readable and release notes can be generated from it.

## Example 1: The everyday branch, commit and release flow

Every step leaves a trace a reviewer can read: a branch named after the change, a commit whose header and body explain it, a pull request with what, why and how it was tested, and a tagged release with notes generated from the merged pull requests. `gh` is GitHub's command-line tool; the same steps work in the web interface.

## Example 2: Grouping a commit log into release notes by type

Because every message starts with a type, a few lines of code turn the history into release notes and choose the next version number: a breaking change means a major bump. Docs, tests and chores are left out of user-facing notes. This is what tools like release-please and semantic-release do at scale.
