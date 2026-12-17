# Chart from file

Plot the CSV data as a line chart with a title, labelled axes and a legend, saved to PNG and PDF.

Name the functions `read_series(path)`, as in P2.1a, and `plot(path, out_name)`, which saves `out_name.png` and `out_name.pdf`. The page has no Matplotlib: the basic checks see which Matplotlib functions you call, and you judge the picture on your own computer.

## Hints

- Reuse read_series from P2.1a, then convert the date strings to datetime objects so the x axis spaces them properly.
- Use fig, ax = plt.subplots(). Then ax.plot(dates, values, label='...'), ax.set_title, ax.set_xlabel, ax.set_ylabel and ax.legend().
- Call fig.savefig twice, once with a .png name and once with a .pdf name. fig.autofmt_xdate() tilts the date labels so they do not overlap.

## Explanation

The ax methods label one chart at a time, which scales better than the plt shortcuts once you have more than one chart. A legend only appears for lines that were given a label. Saving to PDF gives you a sharp picture at any size, which is what the book's project aims for.

## Checklist

- Plot the CSV data as a line chart with a title, labelled axes and a legend, saved to PNG and PDF
- The chart has a title, both axis labels and a legend
- Both a .png and a .pdf file are written, and the dates are real datetime values on the x axis
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
