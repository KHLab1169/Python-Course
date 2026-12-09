from collections import ChainMap, deque, namedtuple
import timeit

recent = deque(maxlen=3)
for page in ["home", "docs", "blog", "about", "contact"]:
    recent.append(page)
print(list(recent))

t_list = timeit.timeit("q.pop(0); q.append(1)", setup="q = list(range(100_000))", number=2000)
t_deque = timeit.timeit("q.popleft(); q.append(1)", setup="from collections import deque; q = deque(range(100_000))", number=2000)
print("deque.popleft faster than list.pop(0):", t_deque < t_list)

Point = namedtuple("Point", "x y")
p = Point(3, 4)
print(p, p.x + p.y, p._replace(y=0), tuple(p))

defaults = {"theme": "light", "font": 14}
user = {"theme": "dark"}
settings = ChainMap(user, defaults)
print(settings["theme"], settings["font"], dict(settings))