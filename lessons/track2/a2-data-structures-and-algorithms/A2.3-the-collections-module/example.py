from collections import ChainMap, Counter, deque, namedtuple

Point = namedtuple("Point", "x y")
p = Point(3, 4)
print(p, p.x, p._replace(y=10))

recent = deque(maxlen=3)
for page in ["home", "docs", "blog", "about"]:
    recent.append(page)
print(list(recent))

defaults = {"theme": "light", "font": 14}
user = {"theme": "dark"}
settings = ChainMap(user, defaults)
print(settings["theme"], settings["font"])

print(Counter("mississippi").most_common(2))