# Examples for P2.3

## Worked example: Reading a URL with urllib

urlopen gives you bytes; decode them to get text. Always pass a timeout so a slow server cannot freeze your program.

## Example 1: Download with a cached fallback

The download fails, so the function returns the cached copy and says so. When the network works, each successful download refreshes the cache, so the fallback is always the most recent good data.

## Example 2: Highlighting the point that matters

All bars are a muted colour except the wettest month, and the annotation tells the reader exactly where to look. The extra headroom from `set_ylim` keeps the label inside the chart.
