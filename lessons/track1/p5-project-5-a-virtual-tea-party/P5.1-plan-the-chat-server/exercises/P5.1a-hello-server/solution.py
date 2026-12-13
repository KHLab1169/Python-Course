# --- hello_server.py ---
import asyncio
import sys

PORT = 5005


async def handle(reader, writer):
    """Runs once for each person who connects."""
    writer.write(b"Welcome! What is your name?\r\n")
    await writer.drain()                          # make sure it is sent
    name = (await reader.readline()).decode().strip() or "stranger"
    writer.write(f"Hello, {name}! Pull up a chair.\r\n".encode())
    await writer.drain()
    writer.close()                                # hang up politely
    await writer.wait_closed()


async def start(port=PORT):
    return await asyncio.start_server(handle, "127.0.0.1", port)


async def main():
    server = await start()
    print(f"Listening. Connect with:  nc 127.0.0.1 {PORT}")
    async with server:
        await server.serve_forever()


if __name__ == "__main__":
    if "--demo" in sys.argv:
        import chat_demo
        asyncio.run(chat_demo.run(start, [("Noor", "Noor")]))
    else:
        asyncio.run(main())

# --- chat_demo.py ---
"""Pretend to be several people typing into the chat, then show what each
person saw. Only used by the --demo runs; real users connect with nc or telnet."""
import asyncio


async def _collect(reader, lines):
    try:
        while True:
            data = await reader.readline()
            if not data:
                break
            lines.append(data.decode().rstrip())
    except ConnectionError:
        pass


async def run(start_server, script, pause=0.1):
    """script is a list of (person, text). The first text a person sends is
    their name. text None means that person disconnects."""
    server = await start_server(0)                     # port 0: any free port
    port = server.sockets[0].getsockname()[1]
    people = {}
    for person, text in script:
        if person not in people:
            reader, writer = await asyncio.open_connection("127.0.0.1", port)
            lines = []
            people[person] = (writer, lines, asyncio.create_task(_collect(reader, lines)))
            await asyncio.sleep(pause)
        writer, lines, task = people[person]
        if text is None:
            writer.close()
        else:
            writer.write((text + "\n").encode())
            await writer.drain()
        await asyncio.sleep(pause)
    for person, (writer, lines, task) in people.items():
        writer.close()
        task.cancel()
        print(f"--- what {person} saw ---")
        print("\n".join(lines))
    server.close()
