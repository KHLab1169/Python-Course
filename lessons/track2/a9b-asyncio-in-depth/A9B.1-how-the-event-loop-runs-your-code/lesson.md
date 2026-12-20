# How the event loop runs your code

Coroutines, tasks and the loop's queue of ready work: why output comes out in the order it does, and why a task you don't keep can vanish.

## Idea

Calling an `async def` function runs none of its body: it returns a **coroutine object**, a paused computation. Something has to drive it. `await coro` drives it from inside another coroutine, in the same flow, like a normal call. `asyncio.create_task(coro)` wraps it in a **task** and hands it to the **event loop**, which starts it on its next turn while your code carries on.

The loop is a simple scheduler. It keeps a queue of **ready callbacks** and runs them one at a time, in the order they became ready. A task runs until its next `await` on something that isn't finished yet, then gives the thread back. When the thing it waited for completes (a timer, a socket, another task), the task goes back on the ready queue. Nothing else ever interrupts it, which is why asyncio code between two `await`s behaves as if it were alone.

Two details explain most surprises. First, `await` on something already finished doesn't pause at all, so a loop of `await`s on quick results can hog the loop; `await asyncio.sleep(0)` is the explicit "let others run" and puts the task at the back of the queue. Second, the loop holds only a **weak reference** to tasks. A task created with `create_task` and not stored anywhere can be garbage collected before it finishes. Keep tasks in a set or, better, in a `TaskGroup`.

## How

- `coro = work()` makes a coroutine; `await coro` runs it now; `task = asyncio.create_task(work())` schedules it.
- A new task starts on the loop's next turn, not at `create_task`; `await asyncio.sleep(0)` yields one turn.
- `task.done()`, `task.result()`, `task.exception()` and `task.add_done_callback(fn)` inspect and react to a task.
- Keep background tasks alive: `tasks.add(task)` and `task.add_done_callback(tasks.discard)`.
- `asyncio.current_task()` and `asyncio.all_tasks()` show what is running, useful when debugging.

## Common mistakes

**Expecting `create_task` to run the coroutine straight away.** It only schedules it: the task's first line runs when the current task next awaits something unfinished.

**Fire and forget.** `asyncio.create_task(send_email())` without keeping the task can lose the email, because nothing holds a strong reference. Errors in it are also lost until the task is garbage collected, which prints "Task exception was never retrieved".

**Thinking `await` always yields.** Awaiting a finished future or a coroutine with no real wait inside runs straight through. A long loop like that starves every other task.

## Key points

- A coroutine object does nothing until it is awaited or wrapped in a task.
- The loop runs ready work in order; a task pauses only at an `await` that has to wait.
- `await asyncio.sleep(0)` hands one turn to the other ready tasks.
- Store every task you create, or let a TaskGroup own it.
