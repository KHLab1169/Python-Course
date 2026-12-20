# Coordination: limits, locks and back-pressure

Semaphores, locks, events, bounded queues and rate limits: keeping many tasks from overwhelming a service or tripping over each other.

## Idea

asyncio has no preemption, but it still has **races**. A task can only be interrupted at an `await`, so any code that checks something, awaits, then acts on what it checked is open to another task changing the world in between. Reading a balance, awaiting a database call, then writing the new balance is the classic case. An `asyncio.Lock` makes that sequence one indivisible step: only one task at a time is inside `async with lock:`.

The other primitives control *how much* happens at once. A `Semaphore(n)` lets at most n tasks into a section, which caps concurrent requests to one server. A bounded `Queue(maxsize=n)` gives **back-pressure**: a producer that gets ahead has to wait at `put` until a consumer catches up, so memory stays flat. An `Event` is a one-shot signal: many tasks `await event.wait()` until one calls `event.set()`.

Concurrency limits and **rate limits** are different things. A semaphore says "no more than 5 in flight"; a rate limit says "no more than 10 per second", however quickly each one finishes. A simple rate limiter remembers when recent calls started and, when the window is full, sleeps until the oldest one falls out of it. Use the loop's clock, `asyncio.get_running_loop().time()`, which is monotonic and is the clock that timeouts use too.

## How

- `lock = asyncio.Lock()`; `async with lock:` around a check-then-act sequence that awaits in the middle.
- `sem = asyncio.Semaphore(5)`; `async with sem:` around each request.
- `queue = asyncio.Queue(maxsize=10)`: `await queue.put(x)` waits when full, `await queue.get()` waits when empty.
- `event = asyncio.Event()`; `await event.wait()` in many tasks; `event.set()` wakes them all.
- `loop.time()` for measuring time inside the loop; `deque` of start times for a sliding-window rate limit.

## Common mistakes

**Believing a single thread means no races.** Any `await` between a check and the action it guards is a gap another task can use.

**Holding a lock across slow, unrelated work.** Everyone else waits. Keep only the check-then-act inside the lock.

**Using a semaphore as a rate limit.** Five fast requests in flight can still mean hundreds per second.

**`time.time()` for scheduling.** Wall-clock time can jump when the system clock is corrected; the loop's clock doesn't.

## Key points

- Races in asyncio happen at `await`s; a Lock closes the gap between check and act.
- Semaphores cap concurrency, bounded queues give back-pressure, events signal.
- A rate limit counts starts per time window, not how many are running.
- Measure with `loop.time()`.
