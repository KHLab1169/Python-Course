import asyncio

async def handle(reader, writer):
    writer.write(b"Name? ")
    await writer.drain()
    name = (await reader.readline()).decode().strip()
    writer.write(f"Hello, {name}!\n".encode())
    await writer.drain()
    writer.close()

async def client(port, name, delay):
    reader, writer = await asyncio.open_connection("127.0.0.1", port)
    await reader.readuntil(b"? ")
    await asyncio.sleep(delay)                       # a slow typist
    writer.write(f"{name}\n".encode())
    reply = (await reader.readline()).decode().strip()
    writer.close()
    return reply

async def main():
    server = await asyncio.start_server(handle, "127.0.0.1", 0)
    port = server.sockets[0].getsockname()[1]
    for reply in await asyncio.gather(client(port, "Slow Sam", 0.3), client(port, "Quick Quinn", 0.0)):
        print(reply)
    server.close()
    await server.wait_closed()

asyncio.run(main())