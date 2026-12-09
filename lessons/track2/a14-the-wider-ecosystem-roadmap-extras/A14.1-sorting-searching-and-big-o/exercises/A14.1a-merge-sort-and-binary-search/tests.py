"""Hidden tests for exercise A14.1a, "Merge sort and binary search".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('merge_sort sorts numbers')
def test_merge_sort_sorts_numbers():
    assert merge_sort([5, 2, 9, 1, 5, 6]) == [1, 2, 5, 5, 6, 9], 'merge_sort([5, 2, 9, 1, 5, 6]) should be [1, 2, 5, 5, 6, 9]'
    assert merge_sort([]) == [] and merge_sort([7]) == [7], 'An empty list and a single item are already sorted'
    import random
    rng = random.Random(4)
    data = [rng.randint(-1000, 1000) for _ in range(500)]
    assert merge_sort(data) == sorted(data), 'merge_sort gives the wrong order for 500 random numbers'


@case('merge_sort returns a new list')
def test_merge_sort_returns_a_new_list():
    data = [3, 1, 2]
    result = merge_sort(data)
    assert data == [3, 1, 2], 'merge_sort must not change the list it was given'
    assert result == [1, 2, 3] and result is not data, 'Return a new list'
    one = [7]
    assert merge_sort(one) is not one, 'Even a one-item list comes back as a new list'


@case('key and stability')
def test_key_and_stability():
    rows = [('b', 2), ('a', 1), ('c', 2), ('d', 1)]
    assert merge_sort(rows, key=lambda r: r[1]) == [('a', 1), ('d', 1), ('b', 2), ('c', 2)], 'Items with equal keys must keep their original order (a stable sort): expected a, d, b, c'
    assert merge_sort(['pear', 'Fig', 'apple'], key=str.lower) == ['apple', 'Fig', 'pear'], 'Sort by key(item), not by the item itself'


@case('no built-in sorting', static=True)
def test_no_built_in_sorting():
    import ast
    tree = ast.parse(code)
    calls = [n.func for n in ast.walk(tree) if isinstance(n, ast.Call)]
    assert not any(isinstance(f, ast.Name) and f.id == 'sorted' for f in calls), 'Write the merge yourself: no sorted()'
    assert not any(isinstance(f, ast.Attribute) and f.attr == 'sort' for f in calls), 'Write the merge yourself: no list.sort()'
    assert not any(isinstance(n, (ast.Import, ast.ImportFrom)) and any(a.name in ('heapq', 'bisect') for a in n.names) or (isinstance(n, ast.ImportFrom) and n.module in ('heapq', 'bisect')) for n in ast.walk(tree)), 'Write both algorithms yourself, without heapq or bisect'


@case('binary_search finds the first match')
def test_binary_search_finds_the_first_match():
    assert binary_search([1, 3, 5, 7], 5) == 2, 'binary_search([1, 3, 5, 7], 5) should be 2'
    assert binary_search([1, 3, 5, 7], 1) == 0 and binary_search([1, 3, 5, 7], 7) == 3, 'Check the first and last positions'
    assert binary_search([1, 2, 2, 2, 3], 2) == 1, 'With duplicates, return the index of the first one (1)'


@case('binary_search reports missing values')
def test_binary_search_reports_missing_values():
    assert binary_search([1, 3, 5, 7], 4) == -1, 'A missing value gives -1'
    assert binary_search([1, 3, 5, 7], 9) == -1 and binary_search([1, 3, 5, 7], 0) == -1, 'Values past either end give -1'
    assert binary_search([], 3) == -1, 'An empty list gives -1'


@case('binary_search looks at few items')
def test_binary_search_looks_at_few_items():
    class Seq:
        """A read-only sequence that counts how many items are looked at."""
        def __init__(self, n):
            self.n, self.reads = n, 0
        def __len__(self):
            return self.n
        def __getitem__(self, i):
            if isinstance(i, slice):
                raise TypeError("slicing copies the data; look at single items instead")
            if i < 0:
                i += self.n
            if not 0 <= i < self.n:
                raise IndexError(i)
            self.reads += 1
            return i * 2
    s = Seq(1_000_000)
    assert binary_search(s, 1_530_864) == 765_432, 'binary_search on a sorted sequence of a million even numbers should find 1530864 at 765432'
    assert s.reads <= 25, f'binary_search looked at {s.reads} items; halving the range each time needs about 20'
    s2 = Seq(1_000_000)
    assert binary_search(s2, 7) == -1 and s2.reads <= 25, 'A missing value should also take about 20 looks'
