import warnings
warnings.simplefilter("always")
warnings.showwarning = lambda msg, cat, *a, **k: print(f"{cat.__name__}: {msg}")

def area_old(w, h):
    warnings.warn("area_old() is deprecated, use area() instead", DeprecationWarning)
    return area(w, h)

def area(w, h):
    return w * h

print(area_old(3, 4))
print(area(3, 4))

warnings.simplefilter("error")
try:
    area_old(1, 1)
except DeprecationWarning as w:
    print("now an error:", w)