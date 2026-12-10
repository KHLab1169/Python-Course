# Examples for P2.1

## Worked example: Reading CSV rows with the csv module

csv handles commas and quotes for you. Every value comes back as text, so convert numbers with int() or float() before doing arithmetic.

## Example 1: Reading a CSV file into two lists

`DictReader` uses the header line for keys, and `int()` turns each count into a number. Returning two parallel lists matches what plotting functions expect: one list for the x axis and one for the y axis.

## Example 2: A first chart saved to a file

Three plotting lines make a real bar chart. The `Agg` backend writes images without opening a window, which is what you want in scripts and on servers; on your own computer, `plt.show()` opens an interactive window instead. The last line just confirms a PNG file was written.
