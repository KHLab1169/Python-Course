# Chart from file

Plot the CSV data as a line chart with a title, labelled axes and a legend, saved to PNG and PDF.

## Hints

- Reuse read_series from P2.1a, then convert the date strings to datetime objects so the x axis spaces them properly.
- Use fig, ax = plt.subplots(). Then ax.plot(dates, values, label='...'), ax.set_title, ax.set_xlabel, ax.set_ylabel and ax.legend().
- Call fig.savefig twice, once with a .png name and once with a .pdf name. fig.autofmt_xdate() tilts the date labels so they do not overlap.

## Explanation

The ax methods label one chart at a time, which scales better than the plt shortcuts once you have more than one chart. A legend only appears for lines that were given a label. Saving to PDF gives you a sharp picture at any size, which is what the book's project aims for.

## Checklist

- Plot the CSV data as a line chart with a title, labelled axes and a legend, saved to PNG and PDF
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
