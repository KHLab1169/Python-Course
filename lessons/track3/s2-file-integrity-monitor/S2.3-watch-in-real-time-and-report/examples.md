# Examples for S2.3

## Worked example: Debouncing a burst of events

Each new event restarts that path's quiet period, so three quick writes give one check. Using whole tenths of a second keeps the arithmetic exact; with floats, 0.7 - 0.2 is slightly less than 0.5.

## Example 1: Debouncing a burst of editor events

Nine raw events collapsed into three checks: the editor's temporary-file dance became one check of `sshd_config`, and three quick writes to `sudoers` became one. Each check happens half a second after the last event for that path, when the file has settled.

## Example 2: Real-time watching by polling, with the same debounced logic

This stands in for watchdog with simple polling so it runs anywhere, but the logic is the same: changes go into a pending map, are processed after a quiet period, and are compared by hash. Saving the file twice without changing it produced no alert; the real escalation and the new script each produced exactly one.
