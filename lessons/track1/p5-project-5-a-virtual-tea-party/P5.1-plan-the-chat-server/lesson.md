# Plan the chat server

What a chat server must do, how clients connect with a terminal tool like telnet or netcat, and why asyncio can handle many connections at once.

## Idea

The fifth project is a **chat server**: people connect from a terminal, type messages, and everyone else sees them. Planning starts with what the server must do: accept connections, ask each person for a name, receive lines of text, send each line to everyone else, and notice when someone leaves. Clients do not need a special program: tools like `telnet` or `nc` (netcat) open a raw text connection, so `nc localhost 6667` is enough to join.

The hard part is that many people are connected **at the same time**, and each one is mostly silent, waiting. A program that handles one client at a time would freeze everyone while it waits for one person to type. **asyncio** solves this neatly: each connection runs in its own coroutine, and whenever a coroutine waits (`await reader.readline()`), the event loop switches to another one that is ready. One thread serves everyone.

Before writing the server, it helps to see the idea in a tiny example: several tasks that each wait for different lengths of time finish in order of their waiting, all running together.

## How

- List the server's jobs: accept, name, broadcast, leave.
- Clients connect with `nc localhost PORT` or `telnet localhost PORT`.
- `asyncio.start_server(handle, host, port)` calls `handle(reader, writer)` for every connection.
- `await reader.readline()` waits for a line without blocking other clients.
- `writer.write(bytes)` then `await writer.drain()` sends data.

## Common mistakes

**Serving one client at a time.** Everyone else freezes while one person types. Use asyncio (or threads).

**Calling `time.sleep` in a coroutine.** It blocks every client. Use `await asyncio.sleep`.

**Forgetting to encode and decode.** Streams carry bytes.

## Key points

- A chat server accepts many clients, names them, broadcasts lines and notices departures.
- Clients can be plain `nc` or `telnet` connections.
- asyncio runs a coroutine per connection in one thread; `await` lets others run while waiting.
- Total time is the longest wait, not the sum.
