# Servers that handle many clients

socketserver, threading so several clients can connect at once, and a first look at asyncio.

## Idea

The echo server in 14.1 handles one client at a time: while it talks to one, everyone else waits. Real servers must serve many clients at once. There are two main approaches. **Threads** give each connection its own thread of execution, so a slow client does not block the others. The `socketserver` module packages this up: write a handler class with a `handle` method, and `ThreadingTCPServer` creates a thread per connection.

The second approach is **asynchronous I/O** with `asyncio`. Instead of many threads, one thread runs many **coroutines** (functions defined with `async def`). Whenever a coroutine has to wait for the network, it says `await`, and the event loop switches to another coroutine that is ready. Because most network time is spent waiting, a single thread can juggle thousands of connections this way.

Threads are simpler to start with and work with ordinary blocking code. asyncio scales further and is what modern web frameworks and chat servers use, but every function in the chain must be written with `async`/`await`. Either way, keep the per-client logic in small functions and remember that shared data touched by several threads needs care (a `Lock`).

## How

- `socketserver.StreamRequestHandler`: override `handle`; read with `self.rfile.readline()`, write with `self.wfile.write()`.
- `socketserver.ThreadingTCPServer((host, port), Handler)` runs each client in its own thread.
- `async def` defines a coroutine; `await` pauses it until a result is ready.
- `asyncio.start_server(handler, host, port)` serves clients; the handler receives a reader and a writer.
- `asyncio.run(main())` starts the event loop; `asyncio.gather(...)` runs coroutines together.
- Protect data shared between threads with `threading.Lock()`.

## Common mistakes

**Calling a blocking function inside a coroutine.** `time.sleep` freezes every coroutine; use `await asyncio.sleep`. The same goes for blocking network or file calls.

**Forgetting `await`.** Calling `reader.readline()` without it returns a coroutine object instead of the line.

**Changing shared data from several threads without a lock.** Updates can be lost. Use `threading.Lock` or keep data per client.

**Starting a thread per client with no limit.** Thousands of threads use a lot of memory; asyncio or a thread pool scales better.

## Key points

- One-at-a-time servers make clients wait; threads or asyncio serve many at once.
- `socketserver.ThreadingTCPServer` gives each client its own thread with little code.
- `async def` and `await` let one thread handle many connections that spend time waiting.
- Never block inside a coroutine, and lock data shared between threads.
