"""Radical-inverse and Halton sampling, implemented directly from their definitions.

Point index zero is included. No SciPy sampling routine is used here.
"""

from math import gcd
from numbers import Integral


def _checked_integer(value, name, minimum):
    if isinstance(value, bool) or not isinstance(value, Integral):
        raise TypeError(f"{name} must be an integer")
    if value < minimum:
        raise ValueError(f"{name} must be at least {minimum}")
    return int(value)


def radical_inverse(n, base):
    """Reflect the base-`base` digits of nonnegative integer `n`.

    The least significant integer digit becomes the first fractional digit.
    For example, n=6 is binary 110 and maps to binary 0.011, or 3/8.
    """
    n = _checked_integer(n, "n", 0)
    base = _checked_integer(base, "base", 2)

    result = 0.0
    weight = 1.0 / base

    while n > 0:
        digit = n % base
        result += digit * weight
        n //= base
        weight /= base

    return result


def first_primes(dimension):
    """Return the first `dimension` primes using trial division."""
    dimension = _checked_integer(dimension, "dimension", 1)
    primes = []
    candidate = 2

    while len(primes) < dimension:
        is_prime = True
        for prime in primes:
            if prime * prime > candidate:
                break
            if candidate % prime == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(candidate)
        candidate += 1

    return primes


def halton(n_points, bases):
    """Return `n_points` rows of Halton coordinates, starting at index zero.

    Coordinate j uses radical_inverse(n, bases[j]). Bases must be integers
    >= 2 and pairwise coprime. For standard Halton, use first_primes(d).
    This preserves the teaching example's halton(n_points, bases) interface.
    """
    n_points = _checked_integer(n_points, "n_points", 0)
    bases = [_checked_integer(base, "base", 2) for base in bases]
    if not bases:
        raise ValueError("at least one base is required")
    for j, base in enumerate(bases):
        if any(gcd(base, previous) != 1 for previous in bases[:j]):
            raise ValueError("bases must be pairwise coprime")

    points = []
    for n in range(n_points):
        point = []
        for base in bases:
            coordinate = radical_inverse(n, base)
            point.append(coordinate)
        points.append(point)

    return points

