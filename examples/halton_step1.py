"""Step 1: generate radical-inverse and Halton points.

Run with: python3 halton_step1.py
Only the Python standard library is required.
Indices start at n=0. For standard Halton points, supply the first d primes.
"""

from math import isclose


def radical_inverse(n, base):
    """Reflect the digits of a nonnegative integer n in integer base >= 2."""
    if n < 0 or base < 2:
        raise ValueError("Require n >= 0 and base >= 2; both must be integers.")

    result = 0.0
    weight = 1.0 / base

    while n > 0:
        digit = n % base
        result += digit * weight
        n //= base
        weight /= base

    return result


def halton(n_points, bases):
    """Return rows of points; coordinate j uses radical inverse in bases[j].

    n_points must be a nonnegative integer. bases must contain distinct primes
    (normally the first d primes), e.g. [2, 3] or [2, 3, 5].
    """
    if n_points < 0 or not bases:
        raise ValueError("Require n_points >= 0 and at least one base.")

    points = []

    for n in range(n_points):
        point = []

        for base in bases:
            coordinate = radical_inverse(n, base)
            point.append(coordinate)

        points.append(point)

    return points


def check_hand_examples():
    """Check against the exact fractions calculated in the lesson."""
    expected_base2 = [0, 1 / 2, 1 / 4, 3 / 4, 1 / 8, 5 / 8, 3 / 8, 7 / 8]
    expected_base3 = [0, 1 / 3, 2 / 3, 1 / 9, 4 / 9, 7 / 9, 2 / 9, 5 / 9, 8 / 9]

    for base, expected in [(2, expected_base2), (3, expected_base3)]:
        for n, target in enumerate(expected):
            actual = radical_inverse(n, base)
            if not isclose(actual, target, rel_tol=0.0, abs_tol=1e-15):
                raise AssertionError(f"Mismatch at n={n}, base={base}.")

    expected_2d = list(zip(expected_base2[:6], expected_base3[:6]))
    for actual_point, target_point in zip(halton(6, [2, 3]), expected_2d):
        for actual, target in zip(actual_point, target_point):
            if not isclose(actual, target, rel_tol=0.0, abs_tol=1e-15):
                raise AssertionError("Two-dimensional point mismatch.")


if __name__ == "__main__":
    check_hand_examples()
    print("All hand-calculated examples passed.")
    print("radical_inverse(6, 2) =", radical_inverse(6, 2))
    print("\nFirst six 2D Halton points (bases 2 and 3):")
    for n, point in enumerate(halton(6, [2, 3])):
        print(f"n={n}: {point}")
