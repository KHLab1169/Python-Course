# Examples for A15.5

## Worked example: A three-way merge and where conflicts come from

Git compares both branches with their common ancestor. A line changed on one side only is taken automatically; a line changed differently on both sides is a conflict, and git writes both versions between markers for a person to resolve. Short-lived branches and small pull requests keep the two sides close, which is the practical way to have fewer conflicts.

## Example 1: One change from branch to merged pull request

The branch name and commit subject say what the change is, the body says why and links the issue, and the PR is small enough to review in minutes. `--force-with-lease` is the safe way to push after a rebase: it refuses if someone else pushed to the branch in the meantime. Squash-merging keeps one tidy commit on main.

## Example 2: What makes a review comment useful

The scoring is a toy, but the pattern is real: the first comment gives the author nothing to act on, while the others say how serious they are, what the problem is and often what would fix it. Praise counts too: it tells the author what to keep doing.
