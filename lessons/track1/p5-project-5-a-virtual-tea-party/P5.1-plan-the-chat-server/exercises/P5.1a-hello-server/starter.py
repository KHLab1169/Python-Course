import asyncio

PORT = 5005


async def handle(reader, writer):
    """Runs once for each person who connects."""


async def main():
    server = await asyncio.start_server(handle, "127.0.0.1", PORT)
    async with server:
        await server.serve_forever()


if __name__ == "__main__":
    asyncio.run(main())
