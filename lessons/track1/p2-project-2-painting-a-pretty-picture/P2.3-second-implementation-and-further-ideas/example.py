from urllib.request import urlopen

# A data: URL carries its content inside the address, so this works offline.
# Swap in a real https:// address and the code stays the same.
url = "data:text/plain;charset=utf-8,date%2Cvalue%0A2026-10-01%2C12%0A"

with urlopen(url, timeout=10) as response:
    raw = response.read()            # bytes, not text
print(type(raw).__name__, len(raw), "bytes")
text = raw.decode("utf-8")
print(text.splitlines())
