# Why not threads?

Run the same job in threads and explain the result using the GIL.

## Hints

- Reuse the prime counter and run the same chunks through ThreadPoolExecutor and ProcessPoolExecutor with the same worker count.
- Only the executor class changes, so write one function that takes the class as an argument.
- In the explanation, use the GIL: in standard CPython only one thread can run Python bytecode at a time, and pure computation never waits, so it never hands over.

## Explanation

Threads give no speedup and are often a little slower, because the GIL lets only one thread compute at a time and switching between them adds overhead. Processes each have their own interpreter, so they run truly in parallel. This is the core rule: threads for waiting, processes for computing. Free-threaded builds of Python 3.13 and later remove the GIL and change this result, but the standard build still has it. Times vary by machine.

## Checklist

- Run the same job in threads and explain the result using the GIL
- Only the executor class changes between the two runs
- The explanation says why threads don't speed up computation and processes do
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
