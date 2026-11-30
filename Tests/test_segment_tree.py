"""Segment tree: point updates and inclusive range sum/min, checked against brute force."""

import random

import pytest

from Non_Linear.range_queries.segment_tree import SegmentTree


def test_small_example():
    tree = SegmentTree([5, 2, 7, 1, 9, 3])
    assert tree.query(0, 5) == 27
    assert tree.query(1, 3) == 10
    tree.update(3, 10)
    assert tree.query(1, 3) == 19
    assert len(tree) == 6


def test_min_kind():
    tree = SegmentTree([5, 2, 7, 1, 9, 3], kind="min")
    assert tree.query(0, 5) == 1
    assert tree.query(4, 5) == 3
    tree.update(3, 8)
    assert tree.query(0, 5) == 2


@pytest.mark.parametrize("kind", ["sum", "min"])
def test_random_against_brute_force(kind):
    rng = random.Random(11)
    combine = sum if kind == "sum" else min
    for _ in range(150):
        n = rng.randint(1, 25)
        values = [rng.randint(-50, 50) for _ in range(n)]
        tree = SegmentTree(values, kind=kind)
        for _ in range(30):
            if rng.random() < 0.4:
                i, v = rng.randrange(n), rng.randint(-50, 50)
                values[i] = v
                tree.update(i, v)
            left = rng.randrange(n)
            right = rng.randrange(left, n)
            assert tree.query(left, right) == combine(values[left:right + 1])


def test_input_is_copied():
    values = [1, 2, 3]
    tree = SegmentTree(values)
    values[0] = 100
    assert tree.query(0, 2) == 6


def test_errors():
    with pytest.raises(ValueError):
        SegmentTree([1], kind="max")
    tree = SegmentTree([1, 2, 3])
    with pytest.raises(IndexError):
        tree.query(0, 3)
    with pytest.raises(IndexError):
        tree.update(-1, 0)
    with pytest.raises(ValueError):
        tree.query(2, 1)
    with pytest.raises(IndexError):
        SegmentTree([]).query(0, 0)
