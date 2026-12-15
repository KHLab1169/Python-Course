# Async echo

Write the same echo server with asyncio.start_server.

## Hints

- asyncio.start_server(callback, host, port) calls your callback with a reader and a writer for every client.
- Inside the callback, loop: line = await reader.readline(); stop when line is empty, otherwise writer.write(line) and await writer.drain().
- Write an async def main() that starts the server and awaits serve_forever(), and run it with asyncio.run(main()).

## Explanation

asyncio handles many clients in a single thread: every await is a point where Python can switch to another client that has data waiting. A common mistake is calling a blocking function such as time.sleep() inside the handler, which freezes every client; use await asyncio.sleep() instead.

## Checklist

- Write the same echo server with asyncio.start_server
- The callback stops when readline() returns an empty line, and awaits writer.drain() after each write
- Nothing in the handler blocks, such as time.sleep(): two clients are served at once
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
