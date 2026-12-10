# Examples for A9.P

## Worked example: A small benchmark helper

Report the best and the median of several runs instead of one timing, which can be thrown off by anything else the machine is doing. Times vary by machine.

## Example 1: Three versions against a local server with delays

A local server with built-in delays makes the comparison repeatable. All three versions return identical results, including the 404, which is what makes the benchmark fair. The sequential version waits for each delay in turn, while the concurrent versions overlap them and finish in about the time of the slowest page.

## Example 2: An honest benchmark: repeats, minimum and median

Each configuration is run five times and the minimum and median are kept, so one unlucky run cannot distort the conclusion. The table shows the pattern you should expect from the real checker: time falls with the concurrency limit until there are no more requests to overlap. The real report would also show the median to reveal noise.
