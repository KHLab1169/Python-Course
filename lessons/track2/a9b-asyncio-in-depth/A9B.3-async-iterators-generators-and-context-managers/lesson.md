# Async iterators, generators and context managers

`async for`, `async def` with `yield`, and `async with`: streaming results and managing resources when each step has to wait.

## Idea

A normal `for` loop calls `next()`, which can't wait. When getting the next item means a network round trip (the next page of results, the next message from a socket), you need an iterator whose "next" is itself awaitable. That is an **async iterator**: it has `__aiter__` and an `async def __anext__`, which raises `StopAsyncIteration` at the end, and you loop over it with `async for`.

You rarely write that class by hand. An `async def` function that contains `yield` is an **async generator**: each `yield` hands one item to the `async for` loop, and between yields it can `await` anything. It is lazy, like a normal generator: nothing is fetched until the loop asks for the next item, and if the loop stops early, the rest is never fetched. Async comprehensions (`[x async for x in source()]`) collect one into a list.

Resources that need waiting to open or close (a connection, a lock on a remote service) use **async context managers**: `async with` calls `await __aenter__()` on the way in and `await __aexit__(...)` on the way out, even when the block raises or is cancelled. `contextlib.asynccontextmanager` builds one from an async generator with a single `yield` inside `try`/`finally`, just like its synchronous twin.

One subtlety: when an `async for` loop breaks out of an async generator early, the generator's cleanup doesn't run until it is garbage collected. Wrap it in `contextlib.aclosing(...)` so its `finally` runs as soon as the loop ends.

## How

- `async def gen(): ... yield item` makes an async generator; `async for item in gen():` consumes it.
- `[item async for item in gen()]` collects it; there is no async `list()`.
- `@contextlib.asynccontextmanager` on `async def opened(): ... try: yield thing finally: await close()`.
- `async with contextlib.aclosing(gen()) as items: async for item in items: ...` closes the generator when the block ends.
- A class needs `__aiter__` (returning self) and `async def __anext__`, raising `StopAsyncIteration` at the end.

## Common mistakes

**Using plain `for` or `with`.** `for item in gen()` on an async generator raises `TypeError: 'async_generator' object is not iterable`. Use `async for` and `async with`.

**Fetching everything first.** Building a list of all pages and then yielding from it throws away the laziness: a loop that only needs the first ten items still waits for every page.

**Cleanup that never runs.** An async generator abandoned by a `break` keeps its connection open until garbage collection. Use `aclosing`.

**Forgetting `try`/`finally` around the `yield`** in an `asynccontextmanager`. Without it, an error in the `with` block skips your cleanup.

## Key points

- `async for` and `async with` are the waiting versions of `for` and `with`.
- An async generator streams results lazily and can await between items.
- `asynccontextmanager` turns setup, `yield`, cleanup into an `async with` resource.
- `aclosing` makes an async generator clean up as soon as the loop is done with it.
