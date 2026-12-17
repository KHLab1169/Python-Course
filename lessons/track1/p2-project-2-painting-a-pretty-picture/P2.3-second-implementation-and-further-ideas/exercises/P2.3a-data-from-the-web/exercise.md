# Data from the web

Download the CSV with urllib before plotting, keeping a local copy as a fallback.

Write `fetch_csv(url, cache_path)`. It saves a good download in `cache_path` and returns that path. If the download fails, it returns the path of the old copy. Without an old copy it stops with `sys.exit` and a message.

## Hints

- Write fetch_csv(url, cache_path). Try to download with urlopen and a timeout, and if it works, write the bytes to cache_path.
- Wrap the download in try/except. urllib raises URLError (from urllib.error) for network problems; also catch TimeoutError.
- In the except branch, check whether cache_path exists. If it does, print a warning and use it; if not, there is nothing to plot, so re-raise or exit with a clear message.

## Explanation

Saving every good download means the chart still works on the train or when the site is down. The local server in the demo stands in for a real website: SimpleHTTPRequestHandler serves files from a folder. Catching every exception with a bare except would also hide your own bugs, so catch only the network errors you expect.

## Checklist

- Download the CSV with urllib before plotting, keeping a local copy as a fallback
- A good download is saved to the cache file
- With the network down, it warns and uses the cache; with no cache either, it says so and stops
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
