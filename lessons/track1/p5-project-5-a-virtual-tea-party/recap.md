# Recap: Project 5: A virtual tea party

## Summary

- asyncio lets one program serve many connections by switching between them while each waits.
- asyncio.start_server calls your handler once per connection with a reader and a writer.
- Network data is bytes: encode when writing, decode when reading, and expect b'' when someone leaves.
- Shared state in one server object is what turns separate connections into a chat.
- try and finally make sure people are removed and announced however they leave.
- Commands found by name with getattr keep the code easy to extend.

## Functions

| Call | What it does |
| --- | --- |
| asyncio.run(coroutine) | Start the event loop and run an async function. |
| asyncio.start_server(handler, host, port) | Accept connections, calling handler for each. |
| await reader.readline() | Wait for one line from a client; b'' means they left. |
| writer.write(bytes) / await writer.drain() | Send data and wait until it has gone out. |
| writer.close() | Hang up a connection. |
| asyncio.open_connection(host, port) | Connect to a server as a client. |
| asyncio.gather(...) | Run several coroutines at the same time. |
| str.partition(sep) | Split into before, separator and after. |

## Next

Project 6 moves to the web: editing a file on a server from any browser, with a password to protect it.

## Explore further

- Add /msg NAME text for private messages.
- Keep the last ten messages of each room and show them to people who join.
- Add a time stamp in front of each message.
- Write a small client with two tasks, one reading the keyboard and one reading the server, so you no longer need nc.
