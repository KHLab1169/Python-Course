# Examples for A9.2

## Worked example: Five threads waiting at once

Five 0.3 s waits finish in about 0.3 s, because a thread that sleeps or waits on the network releases the GIL and lets the others run. join() blocks until a thread has finished. Times vary slightly.

## Example 1: Waiting in parallel with a thread pool

The five waits overlapped, so the whole batch took about 0.35 seconds instead of 1.2. Results arrived in order of completion, and the failure surfaced when its `result()` was called, without disturbing the others.

## Example 2: A race condition, and two fixes

Without a lock, threads interrupted each other between reading and writing `value`, and updates were lost. The `sleep(0)` only makes the unlucky timing happen every time; in real code it happens rarely and at random, which is what makes races so hard to debug. The lock makes the read-modify-write one indivisible step. The last version avoids the problem entirely: each task returns a result and the main thread adds them up.
