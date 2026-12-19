import numpy as np


def smooth_product(points):
    """Evaluate f(x) = product_j (1 + x_j)."""
    return np.prod(1.0 + points, axis=1)

def smooth_exact(d):
    """Exact integral of the smooth product function."""
    return (3 / 2) ** d


def smooth_variance(d):
    """Variance of the smooth product function."""
    return (7 / 3) ** d - (9 / 4) ** d

def nonsmooth(points):
    """Evaluate g(x, y) = |x + y - 1|."""
    return np.abs(points[:, 0] + points[:, 1] - 1)


def nonsmooth_exact():
    """Exact integral of the nonsmooth function."""
    return 1 / 3


def nonsmooth_variance():
    """Variance of the nonsmooth function."""
    return 1 / 18