# Polish

Highlight the maximum point with an annotation and choose clear colours.

## Hints

- Find the position of the highest value with values.index(max(values)).
- ax.annotate(text, xy=(x, y), xytext=(x2, y2), arrowprops=dict(arrowstyle='->')) draws a label with an arrow pointing at the point. Draw the point itself with ax.plot(x, y, 'o').
- Pick two colours that differ in lightness as well as hue, add a light grid with ax.grid(alpha=0.3), and remove the top and right borders with ax.spines.

## Explanation

One highlighted point with a short label tells the reader where to look first. The annotation text sits a few days to the right and a little lower, clear of both the line and the title. Too many colours make a chart harder to read; here everything except the highlight shares one colour.

## Checklist

- Highlight the maximum point with an annotation and choose clear colours
- The highest point is marked, and its label with an arrow doesn't cover the line or the title
- The colours differ in lightness, so the chart still reads in black and white
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
