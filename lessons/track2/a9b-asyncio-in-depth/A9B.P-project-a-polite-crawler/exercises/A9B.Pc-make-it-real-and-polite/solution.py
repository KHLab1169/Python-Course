"""A polite crawler: python crawler.py URL --limit 4 --rate 5 --timeout 10"""

import argparse
import asyncio
import json
from collections import Counter
from html.parser import HTMLParser
from urllib.parse import urldefrag, urljoin, urlsplit
from urllib.robotparser import RobotFileParser

import httpx

from limiter import RateLimiter  # A9B.4
from report import crawl_report  # A9B.Pb


class Links(HTMLParser):
    def __init__(self, base):
        super().__init__()
        self.base, self.found = base, []

    def handle_starttag(self, tag, attrs):
        href = dict(attrs).get("href")
        if tag == "a" and href:
            self.found.append(urldefrag(urljoin(self.base, href)).url)


def make_fetch(client, limiter, robots, host):
    async def fetch(url):
        if not robots.can_fetch("polite-crawler", url):
            raise PermissionError(f"robots.txt disallows {url}")
        await limiter.wait()
        response = await client.get(url)
        response.raise_for_status()
        parser = Links(url)
        parser.feed(response.text)
        return [link for link in parser.found if urlsplit(link).netloc == host]

    return fetch


async def main():
    parser = argparse.ArgumentParser(description="Crawl one site politely.")
    parser.add_argument("url")
    parser.add_argument("--limit", type=int, default=4)
    parser.add_argument("--rate", type=float, default=5, help="requests per second")
    parser.add_argument("--timeout", type=float, default=10)
    parser.add_argument("--out", default="report.json")
    args = parser.parse_args()

    host = urlsplit(args.url).netloc
    async with httpx.AsyncClient(timeout=args.timeout, follow_redirects=True) as client:
        robots = RobotFileParser()
        answer = await client.get(urljoin(args.url, "/robots.txt"))
        robots.parse(answer.text.splitlines() if answer.status_code == 200 else [])
        fetch = make_fetch(client, RateLimiter(max(1, round(args.rate)), 1), robots, host)
        report = await crawl_report(args.url, fetch, limit=args.limit, timeout=args.timeout)

    counts = Counter(report.values())
    print(f"{len(report)} pages: {counts['ok']} ok, {counts['timeout']} timeouts, {counts['error']} errors")
    with open(args.out, "w") as file:
        json.dump(report, file, indent=2, sort_keys=True)


if __name__ == "__main__":
    asyncio.run(main())
