# Examples for A6.1

## Worked example: One iterator, two ways

A generator pauses at each yield and resumes on the next call to next(). Pipelines of generator expressions process one value at a time, so memory stays flat no matter how long the input is.

## Example 1: Watching a generator pause and resume

Creating the generator ran none of its code; each `next` ran just up to the following `yield`, keeping `n` between calls. `list` pulled the remaining values, and once finished the generator is exhausted for good, so `next` returned the default instead of raising StopIteration.

## Example 2: A lazy pipeline over an infinite source

The source never ends, yet the program finished: each stage pulled one value at a time, and `islice` stopped after three alerts. Only the readings needed to find them were ever generated. `yield from` makes the recursive flatten short.
