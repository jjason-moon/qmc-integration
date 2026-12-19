"""Walk through the N = 256 row of the two-dimensional smooth experiment."""

import numpy as np

from qmc.sequences import halton, first_primes
from qmc.integrands import smooth_product, smooth_exact, smooth_variance
from qmc.integration import integrate, relative_rmse


def main():
    """Compute one Halton estimate and score 30 separate MC estimates."""
    N = 256
    d = 2
    runs = 30

    rng = np.random.default_rng(20261129)

    exact = smooth_exact(d)

    # Monte Carlo
    mc_estimates = []

    for _ in range(runs):
        points = rng.random((N, d))
        estimate = integrate(smooth_product, points)
        mc_estimates.append(estimate)

    mc_error = relative_rmse(mc_estimates, exact)

    # Halton QMC
    halton_points = np.asarray(halton(N, first_primes(d)))
    halton_estimate = integrate(smooth_product, halton_points)

    halton_error = relative_rmse(halton_estimate, exact)

    # Theoretical MC relative RMSE
    mc_theory = np.sqrt(smooth_variance(d) / N) / abs(exact)

    print("Exact integral:", exact)
    print("MC empirical relative RMSE:", mc_error)
    print("MC theoretical relative RMSE:", mc_theory)
    print("Halton absolute relative error:", halton_error)


if __name__ == "__main__":
    main()
