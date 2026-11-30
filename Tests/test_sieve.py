"""Sieve, smallest prime factors and factorisation, checked against trial division."""

import math

import pytest

from Number_Theory.sieve import factorize, primes_up_to, smallest_prime_factors


def is_prime(x):
    return x >= 2 and all(x % d for d in range(2, math.isqrt(x) + 1))


def test_small_limits():
    assert primes_up_to(-5) == []
    assert primes_up_to(1) == []
    assert primes_up_to(2) == [2]
    assert primes_up_to(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]


def test_against_trial_division():
    limit = 3000
    assert primes_up_to(limit) == [x for x in range(limit + 1) if is_prime(x)]
    spf = smallest_prime_factors(limit)
    for x in range(2, limit + 1):
        assert spf[x] == next(d for d in range(2, x + 1) if x % d == 0)
        factors = factorize(x, spf)
        assert math.prod(p**e for p, e in factors.items()) == x
        assert all(is_prime(p) for p in factors)


def test_prime_count_up_to_a_million():
    assert len(primes_up_to(10**6)) == 78498


def test_factorize_bounds():
    spf = smallest_prime_factors(10)
    assert factorize(1, spf) == {}
    with pytest.raises(ValueError):
        factorize(11, spf)
    with pytest.raises(ValueError):
        factorize(0, spf)
