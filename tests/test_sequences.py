"""Numerical checks against hand examples and an independent library reference."""

import unittest

import numpy as np
from scipy.stats import qmc as scipy_qmc

from qmc import first_primes, halton, radical_inverse


class SequenceTests(unittest.TestCase):
    def test_hand_calculated_digits(self):
        for base, expected in [
            (2, [0, 1 / 2, 1 / 4, 3 / 4, 1 / 8, 5 / 8, 3 / 8, 7 / 8]),
            (3, [0, 1 / 3, 2 / 3, 1 / 9, 4 / 9, 7 / 9, 2 / 9, 5 / 9, 8 / 9]),
        ]:
            for n, target in enumerate(expected):
                with self.subTest(base=base, n=n):
                    self.assertAlmostEqual(radical_inverse(n, base), target, places=15)

    def test_first_twenty_prime_bases(self):
        self.assertEqual(
            first_primes(20),
            [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71],
        )

    def test_against_unscrambled_scipy(self):
        for dimension in [2, 5, 10, 20]:
            with self.subTest(dimension=dimension):
                actual = np.asarray(halton(257, first_primes(dimension)))
                reference = scipy_qmc.Halton(d=dimension, scramble=False).random(n=257)
                np.testing.assert_allclose(actual, reference, rtol=0, atol=2e-15)
                self.assertEqual(actual.shape, (257, dimension))
                self.assertTrue(np.all((actual >= 0) & (actual < 1)))

    def test_invalid_sequence_inputs(self):
        for n, base in [(-1, 2), (0, 1)]:
            with self.subTest(n=n, base=base):
                with self.assertRaises(ValueError):
                    radical_inverse(n, base)
        with self.assertRaises(TypeError):
            radical_inverse(1.5, 2)
        for bases in [[], [2, 2], [2, 4]]:
            with self.subTest(bases=bases):
                with self.assertRaises(ValueError):
                    halton(8, bases)


if __name__ == "__main__":
    unittest.main()

