"""Random shifts and replicate-based standard errors for numerical integration."""

import numpy as np


def random_shift(points, rng):
    """Apply ONE uniform d-vector to all N rows, wrapping at the unit cube."""
    points = np.asarray(points, dtype=float)
    if points.ndim != 2 or min(points.shape) == 0:
        raise ValueError("Expected a nonempty N by d point array.")
    d = points.shape[1]
    delta = rng.random(d)
    return (points + delta) % 1.0


def estimate_and_se(estimates):
    """Return the mean of independent group estimates and its estimated SE."""
    values = np.asarray(estimates, dtype=float)
    if values.ndim != 1 or values.size < 2:
        raise ValueError("At least two independent estimates are required.")
    R = values.size
    mean = np.mean(values)
    sd = np.std(values, ddof=1)
    return mean, sd / np.sqrt(R)
