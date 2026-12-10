# NumPy arrays

ndarray, dtypes, vectorisation, slicing, broadcasting and aggregation.

## Idea

**NumPy** gives Python fast arrays of numbers. An `ndarray` is a block of memory holding values of one **dtype** (such as `float64`, `int32` or `bool`) arranged in a **shape**: `(7,)` for a week of readings, `(3, 7)` for three cities by seven days. Because the values are packed and typed, NumPy can run operations over a whole array in compiled C code, often a hundred times faster than a Python loop.

That style is called **vectorisation**: instead of looping, write the operation on the whole array. `prices * 1.15` multiplies every element; `temps > 0` produces a boolean array; `temps[temps > 0]` (a **boolean mask**) selects the matching values. Aggregations such as `sum`, `mean`, `max` and `argmax` take an `axis`: `axis=0` collapses rows (one result per column), `axis=1` collapses columns (one result per row).

**Broadcasting** lets arrays of different shapes combine when their dimensions are compatible: a `(3, 7)` table minus a `(3, 1)` column of city averages subtracts each city's own average from its row, without copying data. One subtlety: slicing returns a **view** onto the same memory, so changing the slice changes the original; use `.copy()` when you need independence.

## How

- `np.array(list)`, `np.arange`, `np.linspace`, `np.zeros((r, c))`; `a.shape`, `a.dtype`, `a.ndim`.
- Element-wise maths: `a + b`, `a * 2`, `np.sqrt(a)`; comparisons give boolean arrays.
- Masks: `a[a > 0]`, `np.where(cond, x, y)`, `mask.sum()` counts True values.
- Aggregate with `axis=0` (per column) or `axis=1` (per row); `keepdims=True` keeps shapes broadcastable.
- Broadcasting aligns shapes from the right; size-1 dimensions stretch.
- Slices are views; `.copy()` to detach.

## Common mistakes

**Looping over arrays element by element.** You lose NumPy's speed. Write whole-array expressions.

**Mixing up axes.** `axis=0` gives one result per column; `axis=1` one per row. Check the shape of the result.

**Modifying a slice and expecting the original unchanged.** Slices are views. Copy first.

## Key points

- An ndarray holds one dtype in a shape; operations run in compiled code.
- Vectorise: element-wise maths, comparisons and boolean masks.
- Aggregate along an axis; broadcasting combines compatible shapes.
- Slices are views; use `.copy()` for independence.
