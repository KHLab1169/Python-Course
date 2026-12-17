# Echo server written with asyncio instead of threads.
import asyncio

HOST, PORT = "127.0.0.1", 12345

async def handle_client(reader, writer):
    address = writer.get_extra_info("peername")
    print("Client connected:", address)
    while True:
        line = await reader.readline()      # wait for a line without blocking other clients
        if not line:                        # empty bytes means the client hung up
            break
        writer.write(line.upper())                  # queue the echo
        await writer.drain()                # wait until it is actually sent
    print("Client left:", address)
    writer.close()
    await writer.wait_closed()

async def main():
    server = await asyncio.start_server(handle_client, HOST, PORT)
    print(f"Async echo server on {HOST}:{PORT} (Ctrl+C to stop)")
    async with server:
        await server.serve_forever()

asyncio.run(main())

# Test it with the chat_client.py from the threaded exercise; it works unchanged.
