import asyncio

HOST, PORT = "127.0.0.1", 12345


async def handle_client(reader, writer):
    """Runs once for each client."""


async def main():
    server = await asyncio.start_server(handle_client, HOST, PORT)
    async with server:
        await server.serve_forever()


asyncio.run(main())
