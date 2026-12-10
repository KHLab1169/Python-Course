import io
import timeit

pieces = [str(i) for i in range(100_000)]


def plus_equals():
    s = ""
    for p in pieces:
        s += p
    return s


def join():
    return "".join(pieces)


def string_io():
    buf = io.StringIO()
    for p in pieces:
        buf.write(p)
    return buf.getvalue()


assert plus_equals() == join() == string_io()

for fn in (plus_equals, join, string_io):
    best = min(timeit.repeat(fn, number=10, repeat=5)) / 10
    print(f"{fn.__name__:<12} {best * 1000:7.2f} ms")