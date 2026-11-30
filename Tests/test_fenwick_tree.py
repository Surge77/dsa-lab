"""Fenwick tree: point add, prefix and range sums, checked against brute force."""

import random

import pytest

from Non_Linear.range_queries.fenwick_tree import FenwickTree


def test_small_example():
    tree = FenwickTree([3, 2, -1, 6, 5])
    assert tree.prefix_sum(0) == 3
    assert tree.prefix_sum(4) == 15
    assert tree.range_sum(1, 3) == 7
    tree.add(2, 4)
    assert tree.range_sum(1, 3) == 11
    assert len(tree) == 5


def test_random_against_brute_force():
    rng = random.Random(12)
    for _ in range(150):
        n = rng.randint(1, 30)
        values = [rng.randint(-50, 50) for _ in range(n)]
        tree = FenwickTree(values)
        for _ in range(30):
            if rng.random() < 0.4:
                i, delta = rng.randrange(n), rng.randint(-20, 20)
                values[i] += delta
                tree.add(i, delta)
            left = rng.randrange(n)
            right = rng.randrange(left, n)
            assert tree.range_sum(left, right) == sum(values[left:right + 1])
            assert tree.prefix_sum(right) == sum(values[:right + 1])


def test_errors():
    tree = FenwickTree([1, 2, 3])
    with pytest.raises(IndexError):
        tree.prefix_sum(3)
    with pytest.raises(IndexError):
        tree.add(-1, 1)
    with pytest.raises(ValueError):
        tree.range_sum(2, 0)
