import asyncio

PORT = 5005


class ChatServer:
    def __init__(self):
        self.users = {}                  # writer -> name

    async def handle(self, reader, writer):
        """Runs once for each person who connects."""
        writer.write(b"What is your name?\r\n")


async def main():
    server = await asyncio.start_server(ChatServer().handle, "127.0.0.1", PORT)
    async with server:
        await server.serve_forever()


if __name__ == "__main__":
    asyncio.run(main())
