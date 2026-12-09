import asyncio

async def main():
    reader = asyncio.StreamReader()
    reader.feed_data(b"hello\nhow are you?\n")
    reader.feed_eof()                          # the other side hung up
    count = 0
    while line := await reader.readline():
        count += 1
        print(count, line.decode().strip())
    print("readline returned", repr(await reader.readline()), "so the loop ended")

asyncio.run(main())