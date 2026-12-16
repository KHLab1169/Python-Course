# Hello server

Write an asyncio server that asks each client for a name and greets them.

## Hints

- asyncio.start_server(handle, '127.0.0.1', 5005) calls your async function handle(reader, writer) once for every person who connects.
- In handle, write a question with writer.write(b'...'), then wait for the answer with await reader.readline(). Network data is bytes, so decode() it and strip() the newline.
- Keep the server running with async with server: await server.serve_forever(), and start everything with asyncio.run(main()). Connect from a terminal with nc 127.0.0.1 5005 (or telnet 127.0.0.1 5005).

## Explanation

Every connection gets its own run of handle, so the server code only has to think about one person at a time. Use \r\n line endings because telnet expects them. chat_demo.py plays the part of a person typing so you can test without a second terminal; python hello_server.py starts the real server.

## Checklist

- Write an asyncio server that asks each client for a name and greets them
- Each client is asked for a name and greeted by it
- The bytes from the network are decoded and stripped before use
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
