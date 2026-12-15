# Five charts

Make five clear charts, each with a title that states the finding.

## Hints

- Match the chart to the question: a line for change over time, sorted bars for comparing categories, a histogram for a distribution, a scatter for a relationship, a box plot for spread across groups.
- Compute the finding first, then put it in the title with an f-string, so the title is always true for the data.
- Write one small function per chart that takes the data and a filename, and close each figure with plt.close(fig) after saving.

## Explanation

Each chart answers one question, and the title is computed from the data, so it cannot drift out of date when the data changes. Highlighting one bar and greying the rest directs attention without a legend. Common mistakes: unsorted bars, a y-axis that does not start at zero on a bar chart, and forgetting plt.close, which leaks memory when you make many figures.

## Checklist

- Make five clear charts, each with a title that states the finding
- Each chart type fits its question: line, bars, histogram, scatter or box plot
- Each title states the finding and is computed from the data
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
