# Examples for A12.2

## Worked example: A walking skeleton for an automation tool

The slice is tiny but complete: real input, real logic, real output, a test. Every later feature widens this path instead of building a layer nobody can run.

## Example 1: The skeleton's slice, tested at three levels

The feature is trivial (one hard-coded shift) but the slice crosses every layer: database, API, page, and a check at each level. In the real skeleton the page check would be a Playwright test, and CI plus a deployment would surround it. From here, every feature extends parts that already connect.

## Example 2: The walking-skeleton checklist

Every item is about connecting the pieces, not about features. The last line is deliberate: the skeleton is finished when the slice works end to end and is deployed, and new features wait for the next milestone.
