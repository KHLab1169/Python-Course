# Consecutive runs

Turn [1,1,2,2,2,3] into runs with itertools.groupby.

## Hints

- itertools.groupby groups consecutive equal items, which is exactly what a run is.
- Each group comes as (key, iterator). Turn the iterator into a list or count it.
- groupby only merges neighbours. Unlike SQL GROUP BY, it does not sort first.

## Explanation

groupby walks the input once and starts a new group whenever the value changes. Each group iterator is consumed lazily, so you must use it before moving to the next key. To group all equal items regardless of position, sort the input first.
