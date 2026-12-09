# Group and count

Summarise (city, temperature) readings using Counter and defaultdict(list).

## Hints

- defaultdict(list) collects every temperature per city as you loop.
- Counter(city for city, _ in readings) counts readings per city in one line, and it also works with a condition such as t < 0.
- For each city print the count, min, max and mean, iterating over sorted(by_city).

## Explanation

defaultdict groups values without checking whether the key exists, and Counter counts anything iterable. A Counter returns 0 for a missing key instead of raising, which is why freezing['Vancouver'] works. Each tool does one job, and together they replace a page of manual bookkeeping.
