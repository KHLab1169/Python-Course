# Examples for A9B.1

## Worked example: Who runs first

create_task only schedules: main kept running and printed "main: tasks created" before either task started. The tasks started in the order they were created, when main paused at its first real wait. Awaiting the coroutine directly at the end ran it in main's own flow, after the tasks had finished.

## Example 1: Taking turns with sleep(0)

Each await asyncio.sleep(0) sent the task to the back of the ready queue, so the two counters took strict turns. Without it, the first counter would have run all three steps before the second began.

## Example 2: Keeping background tasks alive

The set holds a strong reference to each task until it finishes, and the done callback removes it. At the end the set is empty and every task's result is known, with nothing lost to the garbage collector.
