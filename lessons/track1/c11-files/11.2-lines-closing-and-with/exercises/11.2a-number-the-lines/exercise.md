# Number the lines

Read a text file and write a new one where each line starts with its line number.

## Hints

- Open the input file for reading and the output file for writing. One with statement can open both: with open(a) as src, open(b, "w") as dst:
- Loop over the input file with enumerate(src, start=1) to get a number and a line together.
- Each line already ends with \n, so write f"{number:3}: {line}" without adding another newline.

## Explanation

Opening both files in one with statement guarantees both are closed. The format spec {number:3} pads numbers to three characters so the text lines up. Adding \n after each line by habit gives you a blank line between every line of output.
