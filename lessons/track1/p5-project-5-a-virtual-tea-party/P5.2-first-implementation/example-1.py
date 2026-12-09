import asyncio

class ChatServer:
    def __init__(self):
        self.writers = {}

    async def broadcast(self, text, sender=None):
        for w in list(self.writers):
            if w is not sender:
                w.write(f"{text}\n".encode())
                await w.drain()

    async def handle(self, reader, writer):
        name = (await reader.readline()).decode().strip()
        self.writers[writer] = name
        await self.broadcast(f"* {name} joined", writer)
        try:
            while line := await reader.readline():
                await self.broadcast(f"{name}: {line.decode().strip()}", writer)
        finally:
            del self.writers[writer]
            await self.broadcast(f"* {name} left")
            writer.close()

async def main():
    chat = ChatServer()
    server = await asyncio.start_server(chat.handle, "127.0.0.1", 0)
    port = server.sockets[0].getsockname()[1]

    ada_r, ada_w = await asyncio.open_connection("127.0.0.1", port)
    ada_w.write(b"Ada\n")
    await ada_w.drain()
    await asyncio.sleep(0.05)
    ben_r, ben_w = await asyncio.open_connection("127.0.0.1", port)
    ben_w.write(b"Ben\nhi Ada!\n")
    await ben_w.drain()
    await asyncio.sleep(0.05)
    ben_w.close()
    await asyncio.sleep(0.05)

    received = []
    while True:
        try:
            line = await asyncio.wait_for(ada_r.readline(), 0.2)
        except asyncio.TimeoutError:
            break
        received.append(line.decode().strip())
    print("Ada saw:", received)
    ada_w.close()
    server.close()
    await server.wait_closed()

asyncio.run(main())