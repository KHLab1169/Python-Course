"""Hidden tests for exercise A2.Pb, "Two builds".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('get marks a key as recently used')
def test_get_marks_a_key_as_recently_used():

    for cls_name in ['OrderedLRU', 'LinkedLRU']:
        cls = ns[cls_name]
        c = cls(2)
        c.put('a', 1); c.put('b', 2)
        assert c.get('a') == 1, f'{cls_name}: get a should return 1'
        c.put('c', 3)
        assert c.get('b') is None, f'{cls_name}: b was least recently used and should be evicted'
        assert list(c.keys()) == ['a', 'c'], f'{cls_name}: keys() should be [a, c], oldest first'


@case('Updating a key')
def test_updating_a_key():
    for cls_name in ['OrderedLRU', 'LinkedLRU']:
        c = ns[cls_name](2)
        c.put('a', 1); c.put('b', 2); c.put('a', 10)
        assert list(c.keys()) == ['b', 'a'] and c.get('a') == 10, f'{cls_name}: putting an existing key replaces the value and makes it newest'


@case('Misses, defaults and capacity 1')
def test_misses_defaults_and_capacity_1():
    for cls_name in ['OrderedLRU', 'LinkedLRU']:
        c = ns[cls_name](1)
        assert c.get('x', 'none') == 'none', f'{cls_name}: a miss returns the default'
        c.put('a', 1); c.put('b', 2)
        assert list(c.keys()) == ['b'], f'{cls_name}: with capacity 1 only the newest key stays'
        try:
            ns[cls_name](0)
        except ValueError:
            pass
        else:
            raise AssertionError(f'{cls_name}(0) should raise ValueError')
