# One feed

Download one RSS feed and print its ten newest headlines.

Write `headlines(url)`, which returns the titles as a list. Feeds have their newest item first.

## Hints

- urlopen(url, timeout=10).read() gives you the feed as bytes, and ET.fromstring accepts bytes directly.
- Collect the items with root.iter('item') and slice the list with [:10]. Most feeds already list the newest stories first.
- Some sites refuse requests without a browser-like User-Agent. Wrap the URL in urllib.request.Request(url, headers={'User-Agent': 'news-reader'}).

## Explanation

The function returns a plain list of titles, which keeps the downloading and the printing separate and easy to test. Run python news1.py for the real BBC feed, or python news1.py --demo to use the sample server in demo_server.py. Forgetting the timeout can leave the program waiting forever on a slow site.

## Checklist

- Download one RSS feed and print its ten newest headlines
- The download has a timeout and a User-Agent header
- At most ten headlines are printed, newest first
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
