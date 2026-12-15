# Broadcasting

Normalise the columns of a matrix to zero mean and unit variance without loops.

## Hints

- X.mean(axis=0) gives one mean per column, shape (n_cols,). Subtracting it from X of shape (n_rows, n_cols) works because NumPy stretches the smaller array across the rows.
- Divide by X.std(axis=0) the same way. Think about a column where every value is the same: its std is 0.
- Verify the result: every column of the output should have mean close to 0 and std close to 1. Use np.allclose rather than ==.

## Explanation

Broadcasting compares shapes from the right: (4, 3) and (3,) line up, so the column means are applied to every row without copying them. For rows you need keepdims=True to get shape (4, 1); without it, (4, 3) - (4,) fails or, worse, silently broadcasts the wrong way on square arrays. Guarding std == 0 avoids NaN columns, a common surprise with real data.

## Checklist

- Normalise the columns of a matrix to zero mean and unit variance without loops
- Each column of the result has mean 0 and standard deviation 1, checked with np.allclose
- A constant column doesn't produce nan or a division-by-zero warning
- The code is split into functions with clear names, and has no leftover debug prints
