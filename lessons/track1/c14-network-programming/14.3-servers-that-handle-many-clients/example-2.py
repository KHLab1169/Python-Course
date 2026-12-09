import asyncio

async def handle(reader, writer):
    line = (await reader.readline()).decode().strip()
    await asyncio.sleep(0.3)                    # waiting lets other clients run
    writer.write(f"{line[::-1]}\n".encode())
    await writer.drain()
    writer.close()

async def client(port, word):
    reader, writer = await asyncio.open_connection("127.0.0.1", port)
    writer.write(f"{word}\n".encode())
    reply = (await reader.readline()).decode().strip()
    writer.close()
    return reply

async def main():
    server = await asyncio.start_server(handle, "127.0.0.1", 0)
    port = server.sockets[0].getsockname()[1]
    loop = asyncio.get_running_loop()
    start = loop.time()
    replies = await asyncio.gather(*(client(port, w) for w in ["stressed", "drawer", "live"]))
    print(replies)
    print("all served in one thread, together:", loop.time() - start < 0.8)
    server.close()
    await server.wait_closed()

asyncio.run(main())