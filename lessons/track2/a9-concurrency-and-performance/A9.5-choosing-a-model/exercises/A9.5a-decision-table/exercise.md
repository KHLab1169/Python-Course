# Decision table

Write a one-page rubric covering I/O-bound, CPU-bound, mixed and many-small-tasks work.

## Hints

- Start the rubric with measuring: if the code is fast enough, the answer is no concurrency at all.
- The central question is what the program does while it is slow: waiting for something outside the process, or computing. Give a quick way to tell, such as watching CPU usage.
- Make a table with rows for I/O-bound with few tasks, I/O-bound with very many connections, CPU-bound, mixed, and many tiny tasks. For each, give a first choice and the reason, then list the costs of each option.

## Explanation

The rubric works because it asks where time goes before naming a tool. Threads and asyncio both help with waiting; only processes (or native code such as NumPy that releases the GIL) help with computing. The last rows cover the cases people get wrong: tiny tasks drown in overhead, and asyncio breaks down if any call blocks. Keep the final step: measure again with the real workload.

## Checklist

- Write a one-page rubric covering I/O-bound, CPU-bound, mixed and many-small-tasks work
- You could explain each point out loud to someone else
