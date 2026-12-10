# Recap: Project 2: Painting a pretty picture

## Summary

- Read data from CSV files with the csv module, skipping comments and converting text to numbers.
- Draw line charts with matplotlib and label them with a title, axis labels and a legend.
- Convert date strings to datetime objects so the time axis is spaced correctly.
- Save charts as PNG for screens and PDF for sharp printing.
- Download data with urllib, keep a local copy, and fall back to it when the network fails.

## Functions

| Call | What it does |
| --- | --- |
| csv.reader / csv.DictReader | Read rows from a CSV file as lists or dictionaries. |
| datetime.strptime(text, pattern) | Turn text into a datetime using a pattern like %Y-%m-%d. |
| plt.subplots() | Create a figure and the axes you draw on. |
| ax.plot / ax.annotate | Draw lines and points; add a label with an arrow. |
| ax.set_title / set_xlabel / set_ylabel / legend | Label the chart. |
| fig.savefig(name) | Save the chart; the extension picks the format. |
| urllib.request.urlopen(url, timeout=...) | Download from a URL as bytes. |
| urllib.error.URLError | Raised when a download fails. |

## Next

Project 3 turns structured data into many files at once: a whole website generated from one XML description.

## Explore further

- Plot a whole year of your own data with one colour per month.
- Add a bar chart under the line chart using two axes in one figure.
- Let the user choose the input file and output name on the command line with argparse.
- Make the program redraw the chart automatically every morning with a scheduled task.
