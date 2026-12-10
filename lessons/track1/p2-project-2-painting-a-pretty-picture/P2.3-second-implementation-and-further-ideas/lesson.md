# Second implementation and further ideas

Fetch the data from the web instead of a file, and improve the picture.

## Idea

The second implementation fetches the data from the web instead of a file you update by hand, so the chart is always current. Many organisations publish data as CSV or JSON at a fixed address. The program downloads it with `urllib` (or `requests`), parses it exactly as before, and draws the chart.

Networks fail, so plan for it. A good pattern is to **cache** every successful download in a local file and fall back to that copy when the network is down, with a message saying which data is being used. That way the chart still works on a train, and a temporary outage never crashes your program.

Then improve the picture: highlight the most important point with `ax.annotate`, add a grid that makes values easier to read, and keep colours consistent. One clear message per chart beats a chart that shows everything.

## How

- Download with `urlopen(url, timeout=10)` and decode the text.
- Save each good download to a cache file; on failure, read the cache and say so.
- Parse with `csv.DictReader(io.StringIO(text))`.
- Highlight one point: `ax.annotate("record", xy=(x, y), xytext=(...), arrowprops={"arrowstyle": "->"})`.
- `ax.grid(alpha=0.3)` adds a light grid.

## Common mistakes

**Crashing when the network is down.** Catch the errors and fall back to a cached copy.

**No timeout.** A slow server would freeze the script. Always pass one.

**Highlighting everything.** If every bar is special, none is. Emphasise one point.

## Key points

- Fetch data from the web so the chart stays current.
- Cache good downloads and fall back to them when the network fails.
- Annotate the one point that matters; keep the rest quiet.
- Light grids and consistent colours make charts easier to read.
