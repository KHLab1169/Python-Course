# Examples for A9B.2

## Worked example: What a cancelled task sees

cancel() threw CancelledError into the task at its sleep. The except block saw it, the finally block cleaned up, and because the error was re-raised the task ended up cancelled, which the caller noticed when it awaited the task.

## Example 1: A timeout and a TaskGroup

The timeout cancelled the slow call at 0.1 seconds and turned the cancellation into a TimeoutError outside the block. In the TaskGroup, the failure of one task cancelled its sibling, which still ran its finally block, and the error arrived wrapped in an ExceptionGroup that except* unpacked.

## Example 2: Shielding work that must finish

The caller gave up after 0.05 seconds, but the save it had shielded carried on and finished, because shield only cancels the caller's await, not the task inside. The caller kept a reference to the task so it could still wait for it later.
