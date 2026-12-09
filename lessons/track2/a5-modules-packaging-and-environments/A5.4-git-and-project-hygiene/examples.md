# Examples for A5.4

## Worked example: The everyday git loop

Staging lets you commit part of your work and keep the rest for later. A commit message says what the change does, in the imperative: Add, Fix, Remove.

## Example 1: From first commit to a tagged release

The ignored folders never appeared in `git status`. The feature was developed on its own branch, the diff showed exactly one added line, and the merge commit joined the two lines of history, as the graph shows. The tag marks the release. Recorded on a real machine; your commit ids will differ.

## Example 2: Semantic versioning as code

Each kind of change bumps one number and resets the ones to its right. The last lines show why versions must be compared as numbers: as text, "1.10.0" sorts before "1.2.0".
