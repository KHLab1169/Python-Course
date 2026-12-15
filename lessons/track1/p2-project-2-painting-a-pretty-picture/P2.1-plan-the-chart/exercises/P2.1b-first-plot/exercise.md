# First plot

Draw a line chart of a few hard-coded values and save it as chart.png.

## Hints

- Import matplotlib.pyplot as plt. plt.plot(x_values, y_values) draws a line.
- plt.savefig('chart.png') writes the picture to a file. Call it before plt.show() if you also want a window.
- If you are on a machine without a screen, add matplotlib.use('Agg') before importing pyplot so nothing tries to open a window.

## Explanation

Three lines are enough for a first chart: make the data, plot it, save it. Open chart.png to see the result. If you remove the Agg line on your own computer you can add plt.show() to open a window. Calling show() before savefig() often saves an empty picture, because the figure is closed when the window closes.

## Checklist

- Draw a line chart of a few hard-coded values and save it as chart.png
- chart.png exists afterwards and shows the line
- savefig is called before any show(), so the saved picture isn't empty
- It runs from a fresh start without errors
