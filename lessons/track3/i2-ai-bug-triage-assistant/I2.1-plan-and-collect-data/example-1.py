import re

def parse_link_header(value):
    links = {}
    for part in value.split(","):
        m = re.search(r'<([^>]+)>;\s*rel="(\w+)"', part)
        if m:
            links[m[2]] = m[1]
    return links

pages = {
    "/issues?page=1": ({"Link": '<https://api.github.com/issues?page=2>; rel="next", <https://api.github.com/issues?page=3>; rel="last"',
                        "X-RateLimit-Remaining": "4999"}, [{"number": 1}, {"number": 2, "pull_request": {}}]),
    "/issues?page=2": ({"Link": '<https://api.github.com/issues?page=3>; rel="next"', "X-RateLimit-Remaining": "4998"}, [{"number": 3}]),
    "/issues?page=3": ({"X-RateLimit-Remaining": "0", "X-RateLimit-Reset": "1795212000"}, [{"number": 4}]),
}

def fetch_all(first="/issues?page=1"):
    path, issues = first, []
    while path:
        headers, body = pages[path]                     # real code: requests.get(url, headers=auth, timeout=10)
        issues += [i for i in body if "pull_request" not in i]
        nxt = parse_link_header(headers.get("Link", "")).get("next")
        path = nxt.replace("https://api.github.com", "") if nxt else None
        if int(headers["X-RateLimit-Remaining"]) == 0 and path:
            print("rate limit reached; would sleep until", headers["X-RateLimit-Reset"])
    return issues

print([i["number"] for i in fetch_all()])
print(parse_link_header(pages["/issues?page=1"][0]["Link"]))