import numpy as np

from qmc.sequences import halton, first_primes
from qmc.integrands import smooth_product, smooth_exact, smooth_variance
from qmc.integration import integrate, relative_rmse


N = 256
d = 2
R = 30

rng = np.random.default_rng(20261129)

exact = smooth_exact(d)

# Monte Carlo
mc_estimates = []

for r in range(R):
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
print("MC empirical RMSE:", mc_error)
print("MC theoretical RMSE:", mc_theory)
print("Halton RMSE:", halton_error)