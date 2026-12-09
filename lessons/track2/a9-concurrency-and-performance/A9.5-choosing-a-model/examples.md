# Examples for A9.5

## Worked example: The two kinds of slow

Threads cut the I/O-bound time by about 8x and do nothing for the CPU-bound time. That one measurement tells you which half of the rubric applies. Times vary by machine.

## Example 1: Diagnosing a task by its CPU use

Comparing CPU time with wall-clock time tells the two kinds apart: the sleeping task used almost no CPU while it waited, while the calculation kept the processor busy the whole time. That ratio is the first thing to check before choosing threads, asyncio or processes.

## Example 2: Mixing models: asyncio with threads and processes

The event loop stayed in charge while four blocking reads ran in threads at once, and CPU work was handed to a process pool, all awaited the same way. This hybrid is how async web servers handle legacy libraries and heavy computations without freezing.
