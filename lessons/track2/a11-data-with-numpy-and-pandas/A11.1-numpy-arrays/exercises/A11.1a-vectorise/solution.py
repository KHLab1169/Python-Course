"""Three loops rewritten with NumPy, checked for equality, then timed.  Run: python vectorise.py"""
import math
import timeit

import numpy as np

rng = np.random.default_rng(0)
values = rng.normal(0, 10, 1_000_000)
values_list = values.tolist()
points = rng.uniform(-1, 1, (200_000, 2))
points_list = points.tolist()


# 1. Reduction: sum of squares of the positive values
def pos_sq_loop(xs):
    total = 0.0
    for x in xs:
        if x > 0:
            total += x * x
    return total


def pos_sq_np(a):
    pos = a[a > 0]          # boolean mask instead of if
    return float((pos * pos).sum())


# 2. Element-wise transform with a condition: clip negatives to 0, then scale to 0..1
def clip_scale_loop(xs):
    clipped = [x if x > 0 else 0.0 for x in xs]
    hi = max(clipped)
    return [c / hi for c in clipped]


def clip_scale_np(a):
    clipped = np.where(a > 0, a, 0.0)   # or np.clip(a, 0, None)
    return clipped / clipped.max()


# 3. Per-row calculation: distance of each 2D point from the origin, count those inside the unit circle
def inside_loop(pts):
    return sum(1 for x, y in pts if math.sqrt(x * x + y * y) <= 1)


def inside_np(p):
    return int((np.sqrt((p ** 2).sum(axis=1)) <= 1).sum())


assert math.isclose(pos_sq_loop(values_list), pos_sq_np(values), rel_tol=1e-9)
assert np.allclose(clip_scale_loop(values_list), clip_scale_np(values))
assert inside_loop(points_list) == inside_np(points)
print(f"pi estimate from the circle test: {4 * inside_np(points) / len(points):.3f}")

print(f"{'task':<24}{'loop':>10}{'numpy':>10}{'speedup':>9}")
for name, loop, vec, lst, arr in [
    ("sum of positive squares", pos_sq_loop, pos_sq_np, values_list, values),
    ("clip and scale", clip_scale_loop, clip_scale_np, values_list, values),
    ("points inside circle", inside_loop, inside_np, points_list, points),
]:
    t_loop = timeit.timeit(lambda: loop(lst), number=3) / 3
    t_vec = timeit.timeit(lambda: vec(arr), number=3) / 3
    print(f"{name:<24}{t_loop * 1000:>8.1f}ms{t_vec * 1000:>8.1f}ms{t_loop / t_vec:>8.0f}x")
