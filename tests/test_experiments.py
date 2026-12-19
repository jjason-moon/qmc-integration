"""Cross-check the sampling and reporting conventions on small examples."""

import unittest

import numpy as np

from experiments.nonsmooth_convergence import compare
from experiments.randomized_qmc import replicates
from experiments.smooth_curve import one_size
from qmc import first_primes, halton
from qmc.integrands import (
    nonsmooth, nonsmooth_exact, nonsmooth_variance,
    smooth_exact, smooth_product, smooth_variance,
)
from qmc.randomization import estimate_and_se


class ExperimentTests(unittest.TestCase):
    def test_same_mc_draws_different_statistics(self):
        N, d, R, seed = 32, 2, 5, 17
        points = np.asarray(halton(N, first_primes(d)))
        mc, rqmc = replicates(points, R, seed)
        raw = np.random.default_rng(seed).random((R * N, d))
        values = smooth_product(raw)
        np.testing.assert_allclose(mc, values.reshape(R, N).mean(axis=1))

        # The benchmark measures the error of ONE group of N points.
        empirical, deterministic, theory = one_size(N, d, R, seed)
        exact = smooth_exact(d)
        self.assertAlmostEqual(empirical, np.linalg.norm(mc - exact) / np.sqrt(R) / exact)
        self.assertAlmostEqual(deterministic, abs(smooth_product(points).mean() - exact) / exact)
        self.assertAlmostEqual(theory, np.sqrt(smooth_variance(d) / N) / exact)

        # The equal-budget MC estimate uses ALL R*N points.
        mean, se = estimate_and_se(mc)
        self.assertAlmostEqual(mean, values.mean())
        self.assertAlmostEqual(se**2, np.sum((mc - mean)**2) / (R * (R-1)))
        shifts = np.random.default_rng([seed, d, N]).random((R, d))
        expected = [smooth_product((points + delta) % 1).mean() for delta in shifts]
        np.testing.assert_allclose(rqmc, expected, rtol=1e-14)

    def test_kink_cancellation(self):
        N = 256
        points = np.asarray(halton(N, first_primes(2)))
        groups = np.random.default_rng(17).random((3, N, 2))
        _, error, theory, first, second = compare(
            nonsmooth, nonsmooth_exact(), nonsmooth_variance(), groups, points)
        self.assertAlmostEqual(theory, 1 / np.sqrt(2 * N))
        self.assertLess(first * second, 0)
        self.assertAlmostEqual(error, abs((first + second) / 2))

    def test_high_coordinates_at_small_budget(self):
        points = np.asarray(halton(32, first_primes(20)))
        np.testing.assert_allclose(points[:, 19], (67 / 71) * points[:, 18])
        self.assertEqual(np.all(points[:, :2] < .5, axis=1).sum(), 9)
        self.assertTrue(np.all(points[:, 18:] < .5))
