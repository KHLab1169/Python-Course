# Examples for A11.3

## Worked example: One chart, labelled and saved

Use the object interface (fig, ax) instead of plt.plot calls: it keeps several charts from drawing on each other. A title that states the finding tells the reader what to look for.

## Example 1: The same data, three questions, three charts

Each panel answers a different question with the form that suits it: a line for change over time with the cause annotated, sorted horizontal bars for comparing stores, and a histogram with the median marked for the distribution. Every title states a finding instead of naming the data.

## Example 2: Quick looks with pandas .plot, saved for a report

`DataFrame.plot` draws one line per column with the index on the x axis and adds a legend, a fast way to look at data. It returns a matplotlib Axes, so labels and saving work as usual. The numbers behind the title are computed alongside, so the claim can be checked.
