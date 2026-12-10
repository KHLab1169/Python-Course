# Quick statistics

Use statistics to print the mean, median and mode of a list of test scores, and collections.Counter for the most common score.

## Hints

- import statistics gives you statistics.mean, statistics.median and statistics.mode.
- Counter(scores).most_common(1) returns a list with one (value, count) pair.
- Unpack that pair into two names, such as value, times = ..., before printing it.

## Explanation

The mean is the average, the median is the middle value once the list is sorted, and the mode is the value that appears most often. Counter tells you how many times as well, which mode does not. With an even number of scores the median is the average of the two middle ones, so it can be a value no student actually got.
