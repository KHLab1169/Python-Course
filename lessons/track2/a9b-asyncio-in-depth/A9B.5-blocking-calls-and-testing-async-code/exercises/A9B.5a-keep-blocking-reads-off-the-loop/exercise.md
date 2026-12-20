# Keep blocking reads off the loop

You have to use a library whose read(path) function is blocking: it doesn't return until the file has arrived, and it has no async version.

Write async def load_all(paths, read) that returns [read(path) for path in paths], in the same order, but without ever calling read on the event loop, and with all the reads running at the same time.

## Hints

- await asyncio.to_thread(read, path) runs one read in a worker thread and waits for it without blocking the loop.
- To run them all at once, make one to_thread(...) per path and pass them all to asyncio.gather.
- gather returns the results in the order you passed them in, whatever order they finish in.

## Explanation

to_thread hands the blocking call to a thread from the default pool, so the loop keeps serving other tasks while the thread waits. gather starts all of them before waiting for any, so ten slow reads take about as long as the slowest one. Calling read directly inside an async def would look asynchronous but freeze every other task until it returned.
