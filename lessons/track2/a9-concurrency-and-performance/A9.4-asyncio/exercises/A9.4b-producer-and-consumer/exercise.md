# Producer and consumer

Build with asyncio.Queue and TaskGroup. Shut down cleanly on cancellation.

Write it as async def pipeline(n_items, n_consumers=3): the producer makes n_items items, the consumers process them, and it returns a list with one entry for each processed item. Use asyncio.sleep in place of real work.

## Hints

- asyncio.Queue(maxsize=...) connects the two sides: the producer awaits put, consumers await get. A maximum size makes a fast producer wait for slow consumers.
- Consumers need to know when to stop. Have the producer put one sentinel object per consumer after the last item.
- Start everything inside async with asyncio.TaskGroup(). In each consumer, catch asyncio.CancelledError only to clean up, then re-raise it. Test cancellation by wrapping the run in asyncio.timeout.

## Explanation

TaskGroup ties the tasks together: the block waits for all of them, and if one fails or the group is cancelled, the rest are cancelled too, so nothing keeps running in the background. The sentinel gives a clean normal shutdown; cancellation gives a clean forced one. Re-raising CancelledError is essential: swallowing it leaves the task running and breaks timeouts. Python 3.13 also offers Queue.shutdown() as an alternative to sentinels.

## Checklist

- Build with asyncio.Queue and TaskGroup
- Each consumer stops at its sentinel, and a full queue makes the producer wait
- Cancelling the program stops every task, with no warnings about tasks that never finished
- Shut down cleanly on cancellation
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
