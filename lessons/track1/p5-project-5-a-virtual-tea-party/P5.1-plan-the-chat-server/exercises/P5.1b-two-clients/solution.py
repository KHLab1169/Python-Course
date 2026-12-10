# --- two_clients.py ---
import asyncio

from hello_server import start        # the server from P5.1a


async def visitor(port, name, think_time):
    reader, writer = await asyncio.open_connection("127.0.0.1", port)
    await reader.readline()                       # the server's question
    await asyncio.sleep(think_time)               # this visitor is slow to answer
    writer.write((name + "\n").encode())
    reply = (await reader.readline()).decode().strip()
    print(f"{name} (thought for {think_time}s) got: {reply}")
    writer.close()


async def main():
    server = await start(0)                       # 0 means any free port
    port = server.sockets[0].getsockname()[1]
    await asyncio.gather(visitor(port, "Slow Sam", 0.5), visitor(port, "Quick Quinn", 0.1))
    server.close()


asyncio.run(main())

# By hand: run  python hello_server.py  and in two other terminals
#   nc 127.0.0.1 5005
# Leave the first one waiting, answer in the second: it is greeted straight away.
