"""Column-wise standardisation with broadcasting.  Run: python normalise.py"""
import numpy as np


def standardise(X: np.ndarray) -> np.ndarray:
    """Return (X - column mean) / column std. Constant columns become 0."""
    X = np.asarray(X, dtype=float)
    mean = X.mean(axis=0)            # shape (n_cols,)
    std = X.std(axis=0)              # shape (n_cols,)
    safe_std = np.where(std == 0, 1.0, std)  # avoid dividing by zero
    return (X - mean) / safe_std     # (n_rows, n_cols) op (n_cols,) broadcasts per row


# columns: height in cm, weight in kg, a constant column
X = np.array([
    [170.0, 65.0, 1.0],
    [182.0, 80.0, 1.0],
    [158.0, 52.0, 1.0],
    [175.0, 72.0, 1.0],
])
Z = standardise(X)
print("shapes:", X.shape, X.mean(axis=0).shape, "->", Z.shape)
print(Z.round(3))

assert np.allclose(Z.mean(axis=0), 0)
assert np.allclose(Z[:, :2].std(axis=0), 1)
assert np.all(Z[:, 2] == 0)

# the same idea along rows needs keepdims so the shapes line up: (4, 3) - (4, 1)
row_centred = X - X.mean(axis=1, keepdims=True)
assert np.allclose(row_centred.mean(axis=1), 0)
print("checks passed")
