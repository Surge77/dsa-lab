"""Longest increasing subsequence, checked against the O(n^2) DP."""

import itertools
import random

from Dynamic_Programming.lis import lis_length, longest_increasing_subsequence


def quadratic_lis(values):
    best = [1] * len(values)
    for i in range(len(values)):
        for j in range(i):
            if values[j] < values[i]:
                best[i] = max(best[i], best[j] + 1)
    return max(best, default=0)


def is_subsequence(sub, values):
    it = iter(values)
    return all(any(x == y for y in it) for x in sub)


def test_examples():
    assert lis_length([10, 9, 2, 5, 3, 7, 101, 18]) == 4
    assert lis_length([7, 7, 7]) == 1
    assert longest_increasing_subsequence([]) == []
    assert longest_increasing_subsequence([3, 1, 2]) == [1, 2]


def test_random_against_quadratic_dp():
    rng = random.Random(72)
    for _ in range(500):
        values = [rng.randint(-10, 10) for _ in range(rng.randint(0, 25))]
        expected = quadratic_lis(values)
        assert lis_length(values) == expected
        seq = longest_increasing_subsequence(values)
        assert len(seq) == expected
        assert all(a < b for a, b in itertools.pairwise(seq))
        assert is_subsequence(seq, values)
