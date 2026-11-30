"""Held-Karp TSP, checked against trying every tour."""

import itertools
import random

import pytest

from Dynamic_Programming.bitmask_dp import travelling_salesman


def brute(dist):
    n = len(dist)
    if n <= 1:
        return 0
    return min(
        sum(dist[a][b] for a, b in itertools.pairwise((0, *order, 0)))
        for order in itertools.permutations(range(1, n))
    )


def test_example():
    dist = [[0, 10, 15, 20], [10, 0, 35, 25], [15, 35, 0, 30], [20, 25, 30, 0]]
    assert travelling_salesman(dist) == 80
    assert travelling_salesman([[0]]) == 0
    assert travelling_salesman([[0, 3], [4, 0]]) == 7


def test_random_asymmetric_against_permutations():
    rng = random.Random(75)
    for _ in range(100):
        n = rng.randint(1, 7)
        dist = [[0 if i == j else rng.randint(1, 50) for j in range(n)] for i in range(n)]
        assert travelling_salesman(dist) == brute(dist)


def test_non_square():
    with pytest.raises(ValueError):
        travelling_salesman([[0, 1]])
