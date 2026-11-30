"""Matrix chain order, checked against trying every parenthesisation."""

import random
from functools import cache

import pytest

from Dynamic_Programming.interval_dp import matrix_chain_order


def brute(dims):
    @cache
    def best(i, j):
        if i == j:
            return 0
        return min(best(i, k) + best(k + 1, j) + dims[i - 1] * dims[k] * dims[j] for k in range(i, j))

    return best(1, len(dims) - 1)


def test_examples():
    assert matrix_chain_order([10, 30, 5, 60]) == 4500
    assert matrix_chain_order([40, 20, 30, 10, 30]) == 26000
    assert matrix_chain_order([5, 10]) == 0


def test_random_against_recursion():
    rng = random.Random(74)
    for _ in range(200):
        dims = [rng.randint(1, 30) for _ in range(rng.randint(2, 9))]
        assert matrix_chain_order(dims) == brute(dims)


def test_too_few_dimensions():
    with pytest.raises(ValueError):
        matrix_chain_order([5])
