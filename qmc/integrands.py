"""Test integrands and their moments under a uniform input on the unit cube."""

import numpy as np


def smooth_product(points):
    """Evaluate the d-dimensional product at each row of points."""
    return np.prod(1.0 + points, axis=1)


def smooth_exact(d):
    """The integral factors into d copies of the integral of 1 + x."""
    return (3 / 2)**d


def smooth_variance(d):
    """Variance of a single function value, using E[(1 + U)^2] = 7/3."""
    return (7 / 3)**d - (9 / 4)**d


def nonsmooth(points):
    """Evaluate |x + y - 1| on the unit square."""
    if points.ndim != 2 or points.shape[1] != 2:
        raise ValueError("The kink example requires two coordinates per point.")
    return np.abs(points[:, 0] + points[:, 1] - 1)


def nonsmooth_exact():
    """The two triangles on either side of the kink each contribute 1/6."""
    return 1 / 3


def nonsmooth_variance():
    """E[|X + Y - 1|^2] - (1/3)^2 = 1/6 - 1/9."""
    return 1 / 18
