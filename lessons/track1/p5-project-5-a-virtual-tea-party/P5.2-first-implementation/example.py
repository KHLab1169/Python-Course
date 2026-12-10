import asyncio


async def main():
    reader = asyncio.StreamReader()          # the same kind of reader a server gets
    reader.feed_data(b"hello\nhow are you?\n")
    reader.feed_eof()                        # pretend the client disconnected

    while line := await reader.readline():
        print("got:", line.decode().strip())
    print("readline returned", await reader.readline(), "so the client has left")


asyncio.run(main())
