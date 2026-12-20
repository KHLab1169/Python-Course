# Cancellation and cleanup

How a task is stopped from outside, how timeouts and TaskGroups use that, and how to clean up without breaking it.

## Idea

Cancelling a task doesn't kill it on the spot. `task.cancel()` asks the loop to throw `asyncio.CancelledError` into the task at the `await` where it is paused. From the task's point of view, that `await` raised. The exception travels up through its `try`/`finally` blocks and `async with` exits, so files get closed and locks released, and when it leaves the task, the task is marked cancelled.

Almost everything in asyncio is built on this. `asyncio.timeout(5)` cancels the block when time runs out and turns the `CancelledError` into a `TimeoutError` at the block's edge. A `TaskGroup` cancels the remaining tasks as soon as one fails, waits for them to finish cleaning up, then raises everything that went wrong together as an `ExceptionGroup`. `asyncio.run` cancels whatever is left when `main` returns.

So the one rule is: **let `CancelledError` through**. Catch it only to clean up, then re-raise it. Swallowing it (with `except asyncio.CancelledError: pass`, or a bare `except BaseException`) leaves a task that won't stop, a timeout that doesn't fire, and a TaskGroup that hangs. `CancelledError` derives from `BaseException`, not `Exception`, precisely so that ordinary `except Exception` handlers don't swallow it.

When some work must finish even if the caller gives up (writing a record that is half done), `asyncio.shield(aw)` protects it: cancelling the outer `await` doesn't cancel the shielded task. Use it rarely, and keep a reference to what you shielded.

## How

- `task.cancel()` requests cancellation; `await task` then raises `CancelledError`; `task.cancelled()` tells you afterwards.
- `try: ... finally: cleanup()` runs on cancellation too; `except asyncio.CancelledError: ...; raise` if you need to know.
- `async with asyncio.timeout(seconds):` raises `TimeoutError` after the block is cancelled; `asyncio.timeout(None)` means no limit.
- `except* ValueError as group:` handles one kind of error from an `ExceptionGroup`; `group.exceptions` lists them.
- `await asyncio.shield(task)` protects a task from the caller's cancellation.

## Common mistakes

**Swallowing `CancelledError`.** Code that catches it and carries on can't be stopped by timeouts or TaskGroups. Re-raise it after cleaning up.

**Catching `TimeoutError` inside the timeout block.** The block is cancelled first and the `TimeoutError` only appears at its edge, so the `except` has to be outside the `async with`.

**Awaiting in `finally` without thinking.** Cleanup that awaits can itself be slow. Keep it short, or give it its own small timeout.

**Handling an `ExceptionGroup` with plain `except ValueError`.** A TaskGroup wraps errors in a group, so a plain `except ValueError` doesn't match. Use `except*`.

## Key points

- Cancellation is an exception thrown in at an `await`; `finally` and `async with` still run.
- Timeouts and TaskGroups are built on cancellation, so swallowing it breaks them.
- A TaskGroup cancels the siblings of a failed task and raises an `ExceptionGroup`.
- `shield` protects work that must finish, at the price of outliving the caller.
