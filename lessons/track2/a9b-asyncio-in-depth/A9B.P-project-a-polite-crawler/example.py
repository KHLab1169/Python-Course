import asyncio

SITE = {
    "/": ["/about", "/blog"],
    "/about": ["/"],
    "/blog": ["/blog/1", "/blog/2"],
    "/blog/1": ["/blog"],
    "/blog/2": ["/broken"],
}


class FakeSite:
    def __init__(self, pages):
        self.pages = pages
        self.in_flight = 0
        self.peak = 0
        self.requests = []

    async def fetch(self, url):
        self.requests.append(url)
        self.in_flight += 1
        self.peak = max(self.peak, self.in_flight)
        try:
            await asyncio.sleep(0.01)  # a network round trip
            if url not in self.pages:
                raise ConnectionError(f"no such page: {url}")
            return self.pages[url]
        finally:
            self.in_flight -= 1


async def main():
    site = FakeSite(SITE)
    print(await site.fetch("/"))
    try:
        await site.fetch("/broken")
    except ConnectionError as error:
        print("error:", error)
    print("requests:", site.requests)


asyncio.run(main())
