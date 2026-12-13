# Examples for A8B.2

## Worked example: Registered markers, tiers and a typo

The first run used `-m "not slow and not network"` and deselected the two tests in the slower tiers. The second run added a test marked `slwo`, a typo: because `--strict-markers` is in `addopts`, pytest stopped with an error instead of quietly running it as a fast test.

## Example 1: A strict xfail after the bug is fixed

The first xfail failed as expected (`XFAIL`). The second test's bug has been fixed, so it passed; with `strict=True` an unexpected pass is reported as `XPASS(strict)` and fails the run, which tells you to remove the stale mark.
