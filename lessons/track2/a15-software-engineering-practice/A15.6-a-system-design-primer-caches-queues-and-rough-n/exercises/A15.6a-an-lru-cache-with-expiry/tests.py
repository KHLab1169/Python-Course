"""Hidden tests for exercise A15.6a, "An LRU cache with expiry".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('get and put')
def test_get_and_put():
    c = LRUCache(2)
    assert c.get('a') is None, 'A missing key gives None'
    c.put('a', 1)
    c.put('b', 2)
    assert c.get('a') == 1 and c.get('b') == 2 and len(c) == 2, 'Stored values come back'
    c.put('a', 10)
    assert c.get('a') == 10 and len(c) == 2, 'Putting an existing key replaces its value'


@case('the least recently used item is dropped')
def test_the_least_recently_used_item_is_dropped():
    c = LRUCache(2)
    c.put('a', 1)
    c.put('b', 2)
    c.get('a')
    c.put('c', 3)
    assert c.get('b') is None, 'b was used least recently (a was read after it), so b is dropped'
    assert c.get('a') == 1 and c.get('c') == 3 and len(c) == 2, 'a and c stay'
    c.put('a', 5)
    c.put('d', 4)
    assert c.get('c') is None and c.get('a') == 5, 'put also counts as using a key'


@case('items expire after ttl')
def test_items_expire_after_ttl():
    c = LRUCache(5, ttl=10)
    c.put('k', 'v', now=100)
    assert c.get('k', now=109) == 'v', 'Younger than ttl: still there'
    assert c.get('k', now=110) is None and len(c) == 0, 'At now - stored >= ttl the item has expired and is removed'
    c.put('k', 'v2', now=200)
    c.get('k', now=205)
    assert c.get('k', now=210) is None, 'Reading does not restart the clock: expiry counts from when it was put'
    c2 = LRUCache(1)
    c2.put('x', 1, now=0)
    assert c2.get('x', now=10**9) == 1, 'With ttl=None nothing expires'


@case('hit rate')
def test_hit_rate():
    c = LRUCache(2, ttl=5)
    assert c.hit_rate() == 0.0, 'No lookups yet: 0.0'
    c.put('a', 1, now=0)
    c.get('a', now=1)
    c.get('zzz', now=1)
    c.get('a', now=2)
    c.get('a', now=9)
    assert (c.hits, c.misses) == (2, 2), 'Two hits, then a miss for zzz and a miss for the expired a; got ' + repr((c.hits, c.misses))
    assert c.hit_rate() == 0.5, 'hit_rate is hits / lookups'


@case('capacity must be positive')
def test_capacity_must_be_positive():
    try:
        LRUCache(0)
    except ValueError:
        pass
    else:
        raise AssertionError('LRUCache(0) raises ValueError')
