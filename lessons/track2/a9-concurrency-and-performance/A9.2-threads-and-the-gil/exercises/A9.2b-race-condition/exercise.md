# Race condition

Make a counter race with threads, show wrong totals, then fix it with a Lock.

## Hints

- A race needs a read, a change and a write that another thread can interleave with. Write the increment as two steps: read counter into a local, then write the local plus one.
- Modern CPython switches threads rarely enough that plain counter += 1 may look safe in a short test. Put time.sleep(0) between the read and the write to force a switch.
- Fix it by holding a threading.Lock around the read-and-write with a with block. Run both versions and compare the totals.

## Explanation

Two threads read the same value, both add one, and both write it back: one increment is lost. With the forced switch nearly every increment is lost, so the total ends far below the expected 40,000. The GIL does not prevent this, because it only guarantees that one bytecode runs at a time, and counter += 1 is several bytecodes. A race that never shows up in a test can still happen in production; a lock (or not sharing the data) is the fix, not luck.

## Checklist

- Make a counter race with threads, show wrong totals
- Without the lock the total comes out wrong; with it, the total is right every run
- The lock covers the whole read and write, through a with block
- Fix it with a Lock
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
