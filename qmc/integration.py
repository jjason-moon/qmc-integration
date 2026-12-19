import numpy as np


def integrate(func, points):
    """Estimate the integral by averaging function values."""
    return np.mean(func(points))


def relative_rmse(estimates, exact):
    """Compute the relative root mean square error."""
    estimates = np.asarray(estimates)
    return np.sqrt(np.mean((estimates - exact) ** 2)) / np.abs(exact)