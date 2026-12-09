# Examples for A12.3

## Worked example: Keep the rules in pure functions

The rule has no HTTP, database or clock inside it, so it can be tested with plain values in milliseconds. The endpoint becomes a thin wrapper: load data, call the function, return the result.

## Example 1: One slice, driven by its done criteria

Each done criterion from the spec became a check before the implementation existed, and the slice is finished when all of them pass. In the project these would be API tests and one browser test, merged in a single pull request with the code that makes them pass.

## Example 2: A pull request description for one slice

A good PR description tells a reviewer what changed, why, how it works and how it is tested, and names what was deliberately left out. Even on a solo project, these descriptions form a readable history that shows employers how you think.
