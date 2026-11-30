"""Lazy segment tree: range add and range sum, against a plain list."""

import random

import pytest

from Non_Linear.range_queries.lazy_segment_tree import LazySegmentTree


def test_example():
    tree = LazySegmentTree([1, 2, 3, 4, 5])
    assert tree.query(0, 4) == 15
    tree.add(1, 3, 10)
    assert tree.query(0, 4) == 45
    assert tree.query(2, 2) == 13
    assert len(tree) == 5


def test_random_against_list():
    rng = random.Random(94)
    for _ in range(200):
        n = rng.randint(1, 30)
        values = [rng.randint(-20, 20) for _ in range(n)]
        tree = LazySegmentTree(values)
        for _ in range(40):
            left = rng.randrange(n)
            right = rng.randrange(left, n)
            if rng.random() < 0.5:
                delta = rng.randint(-10, 10)
                tree.add(left, right, delta)
                for i in range(left, right + 1):
                    values[i] += delta
            else:
                assert tree.query(left, right) == sum(values[left:right + 1])


def test_errors():
    tree = LazySegmentTree([1, 2, 3])
    with pytest.raises(IndexError):
        tree.add(0, 3, 1)
    with pytest.raises(ValueError):
        tree.query(2, 1)
    with pytest.raises(IndexError):
        LazySegmentTree([]).query(0, 0)
