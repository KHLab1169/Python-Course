def make_request(url, /, *, method="GET", timeout=10, **headers):
    """Describe an HTTP request; url is positional, the rest must be named."""
    names = ", ".join(f"{k.replace('_', '-')}: {v}" for k, v in headers.items())
    return f"{method} {url} (timeout {timeout}s) [{names}]"

print(make_request("https://example.com"))
print(make_request("https://example.com", method="POST", user_agent="demo", accept="json"))
try:
    make_request("https://example.com", "POST")
except TypeError as error:
    print("TypeError:", error)

def stats(values):
    return min(values), max(values), sum(values) / len(values)

low, high, mean = stats([4, 8, 15, 16, 23, 42])
print(low, high, round(mean, 2))