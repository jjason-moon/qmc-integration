"""Checks for the integral benchmarks, error metrics, and random shifts."""

import unittest

import numpy as np

from qmc.integrands import (
    nonsmooth, nonsmooth_exact, nonsmooth_variance,
    smooth_exact, smooth_product, smooth_variance,
)
from qmc.integration import integrate, relative_rmse
from qmc.randomization import estimate_and_se, random_shift


class IntegrationTests(unittest.TestCase):
    def test_function_values_and_mean(self):
        points = np.array([[0., 0.], [.25, .75], [.5, .75]])
        np.testing.assert_allclose(smooth_product(points), [1., 1.25*1.75, 1.5*1.75])
        np.testing.assert_allclose(nonsmooth(points), [1., 0., .25])
        self.assertAlmostEqual(integrate(nonsmooth, points), 1.25 / 3)
        with self.assertRaises(ValueError):
            nonsmooth(np.zeros((4, 3)))

    def test_exact_moments(self):
        self.assertEqual(smooth_exact(2), 2.25)
        self.assertAlmostEqual(smooth_variance(1), 1 / 12)
        for d in (2, 5, 10, 20):
            self.assertAlmostEqual(smooth_variance(d) / smooth_exact(d)**2,
                                   (28 / 27)**d - 1)
        self.assertEqual(nonsmooth_exact(), 1 / 3)
        self.assertAlmostEqual(nonsmooth_variance() + nonsmooth_exact()**2, 1 / 6)

    def test_relative_rmse_scores_each_estimate(self):
        # An average of 1 and 3 would give zero error and hide the spread.
        self.assertEqual(relative_rmse([1, 3], 2), .5)
        self.assertEqual(relative_rmse(1.5, 2), .25)
        with self.assertRaises(ValueError):
            relative_rmse([1, 3], 0)

    def test_shift_is_shared_and_wraps(self):
        points = np.array([[0., 0.], [.99, .99], [.12, .77]])
        rng = np.random.default_rng(42)
        reference = np.random.default_rng(42)
        for _ in range(2):
            delta = reference.random(2)
            shifted = random_shift(points, rng)
            np.testing.assert_allclose(shifted, (points + delta) % 1)
            self.assertTrue(np.all((0 <= shifted) & (shifted < 1)))

    def test_se_of_the_replicate_mean(self):
        mean, se = estimate_and_se([1., 2., 3.])
        self.assertEqual(mean, 2.)
        self.assertAlmostEqual(se, 1 / np.sqrt(3))
        for values in ([2.], [[1., 2.], [3., 4.]]):
            with self.assertRaises(ValueError):
                estimate_and_se(values)
