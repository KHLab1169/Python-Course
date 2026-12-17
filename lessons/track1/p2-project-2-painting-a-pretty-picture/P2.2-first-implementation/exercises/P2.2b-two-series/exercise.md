# Two series

Add a second series to the same chart, such as a 7-day average.

Work the average out in a function `moving_average(values, n)`. It returns one average for each run of `n` values in a row, so `n - 1` items fewer than it was given.

## Hints

- A 7-day average for day i is the mean of the values from i-6 to i. For the first six days there are not enough values yet, so start the average on day seven.
- Write moving_average(values, n) that returns a list. Slice values[i - n + 1:i + 1] and divide its sum by n.
- Plot the average against dates[n - 1:] so both lists have the same length, and give it its own label and line style.

## Explanation

The average smooths out day-to-day noise so the trend is easier to see. Plotting it against dates[6:] lines each average up with the last day it covers. Plotting it against all the dates gives a 'x and y must have same first dimension' error, the most common mistake here.

## Checklist

- Add a second series to the same chart, such as a 7-day average
- The 7-day average starts on day seven and is plotted against dates[6:]
- The legend names both series
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
