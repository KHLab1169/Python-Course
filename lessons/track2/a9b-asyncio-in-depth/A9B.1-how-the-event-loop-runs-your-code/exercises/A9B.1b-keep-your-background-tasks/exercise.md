# Keep your background tasks

Write a class Background that runs fire-and-forget work safely.

- spawn(coro) starts the coroutine as a task, keeps a strong reference to it in the set self.tasks, and returns the task. A finished task leaves the set by itself.
- async drain() waits until every task has finished, including tasks that a running task spawns while drain is waiting. A task that fails must not stop drain.

## Hints

- spawn: task = asyncio.create_task(coro), then self.tasks.add(task).
- task.add_done_callback(self.tasks.discard) removes the task from the set as soon as it finishes, whatever the outcome.
- In drain, gather a snapshot of the set with return_exceptions=True, and repeat while the set isn't empty: tasks may spawn new tasks.

## Explanation

The event loop holds tasks only weakly, so a task that nobody stores can disappear before it finishes. The set is the strong reference, and the done callback keeps the set from growing forever. drain loops because gathering a snapshot misses tasks started later; return_exceptions=True means one failure doesn't abandon the wait for the rest. A TaskGroup gives you all this for tasks that belong to one block; Background is for work that outlives the code that started it.
