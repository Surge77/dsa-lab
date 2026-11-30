"""Modular exponentiation and nCr mod p, checked against pow and math.comb."""

import math
import random

import pytest

from Number_Theory.modular import MOD, Binomial, mod_pow


def test_mod_pow_against_builtin():
    rng = random.Random(83)
    for _ in range(2000):
        base, exponent, mod = rng.randint(-10**9, 10**9), rng.randint(0, 10**12), rng.randint(1, 10**9)
        assert mod_pow(base, exponent, mod) == pow(base, exponent, mod)
    assert mod_pow(5, 0, 1) == 0


def test_mod_pow_errors():
    with pytest.raises(ValueError):
        mod_pow(2, -1, 7)
    with pytest.raises(ValueError):
        mod_pow(2, 3, 0)


def test_binomial_against_math_comb():
    table = Binomial(300)
    for n in range(301):
        for r in range(-1, n + 2):
            expected = math.comb(n, r) % MOD if 0 <= r <= n else 0
            assert table.ncr(n, r) == expected


def test_small_prime():
    table = Binomial(12, mod=13)
    assert all(table.ncr(12, r) == math.comb(12, r) % 13 for r in range(13))


def test_binomial_errors():
    with pytest.raises(ValueError):
        Binomial(13, mod=13)
    with pytest.raises(ValueError):
        Binomial(-1)
    with pytest.raises(IndexError):
        Binomial(5).ncr(6, 2)
