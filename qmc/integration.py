"""Equal-weight integration and errors relative to known nonzero integrals."""

import numpy as np


def integrate(func, points):
    """Average the integrand over the rows of a point array on the unit cube."""
    return np.mean(func(points))


def relative_rmse(estimates, exact):
    """Score estimates separately before averaging their squared errors.

    A single deterministic estimate gives the absolute relative error.
    """
    estimates = np.asarray(estimates)
    if estimates.size == 0 or exact == 0:
        raise ValueError("Relative RMSE needs estimates and a nonzero integral.")
    return np.sqrt(np.mean((estimates - exact) ** 2)) / np.abs(exact)
