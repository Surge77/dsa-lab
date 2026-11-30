"""GCD, extended GCD, modular inverse and LCM, checked against the math module."""

import math
import random

import pytest

from Number_Theory.gcd import extended_gcd, gcd, lcm, mod_inverse


def test_examples():
    assert gcd(48, 18) == 6
    assert gcd(0, 0) == 0
    assert gcd(-12, 8) == 4
    assert extended_gcd(240, 46)[0] == 2
    assert mod_inverse(3, 11) == 4
    assert lcm(4, 6) == 12 and lcm(0, 5) == 0


def test_random_against_math():
    rng = random.Random(81)
    for _ in range(2000):
        a, b = rng.randint(-10**6, 10**6), rng.randint(-10**6, 10**6)
        g, x, y = extended_gcd(a, b)
        assert g == math.gcd(a, b) == gcd(a, b)
        assert a * x + b * y == g
        assert lcm(a, b) == math.lcm(a, b)


def test_mod_inverse_against_pow():
    rng = random.Random(82)
    for _ in range(1000):
        m = rng.randint(1, 10**4)
        a = rng.randint(0, 10**5)
        if math.gcd(a, m) == 1:
            assert mod_inverse(a, m) == pow(a, -1, m)
        else:
            with pytest.raises(ValueError):
                mod_inverse(a, m)


def test_bad_modulus():
    with pytest.raises(ValueError):
        mod_inverse(3, 0)
