import csv
import io
from pathlib import Path
from urllib.error import URLError
from urllib.request import urlopen

CACHE = Path("rain_cache.csv")
CACHE.write_text("month,rain_mm\nSep,85\nOct,90\nNov,95\n")      # a copy saved on an earlier run

def fetch(url):
    try:
        with urlopen(url, timeout=3) as r:
            text = r.read().decode("utf-8")
        CACHE.write_text(text)
        return text, "downloaded"
    except (URLError, TimeoutError):
        return CACHE.read_text(), "using the cached copy (network unavailable)"

text, source = fetch("http://127.0.0.1:9/rain.csv")             # nothing listens here, so it fails
rows = list(csv.DictReader(io.StringIO(text)))
print(source)
print([(r["month"], int(r["rain_mm"])) for r in rows])