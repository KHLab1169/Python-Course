# First implementation

Plot the data from the file with a title, axis labels and a legend, saved to PNG and PDF.

## Idea

The first real implementation plots your data properly: a line or bar chart with a **title**, **axis labels** with units, and a **legend** when there is more than one series, saved as both PNG (for web pages and slides) and PDF (for printing, since it stays sharp at any size). These details turn a picture into something a reader understands without you standing next to it.

matplotlib has two styles. The quick `plt.plot(...)` style is fine for one chart. The **object-oriented** style, `fig, ax = plt.subplots()` followed by `ax.plot(...)`, `ax.set_title(...)` and so on, is clearer once a figure has several parts, and it is what most real code uses. Use it from the start.

Dates deserve care. Convert date strings with `datetime.strptime` so matplotlib places them correctly on a time axis (including gaps), instead of treating them as evenly spaced labels. A moving average over a few days can make the trend easier to see.

## How

- `fig, ax = plt.subplots(figsize=(8, 4))`, then `ax.plot(x, y, label="...")`.
- `ax.set_title`, `ax.set_xlabel`, `ax.set_ylabel` (with units), `ax.legend()`.
- `fig.savefig("chart.png", dpi=150)` and `fig.savefig("chart.pdf")`.
- Parse dates with `datetime.strptime`; `fig.autofmt_xdate()` tilts date labels so they fit.
- Smooth noisy data with a moving average.

## Common mistakes

**Charts without labels or units.** A reader cannot tell what "8000" means. Always label axes and add a title.

**Plotting dates as text.** Uneven gaps disappear. Parse them into dates.

**Only saving PNG.** It looks blurry when printed large. Save a PDF too.

## Key points

- Use `fig, ax = plt.subplots()` and the `ax.set_...` methods.
- Every chart needs a title, labelled axes with units, and a legend for several series.
- Parse dates so the time axis is correct.
- Save PNG for screens and PDF for print.
