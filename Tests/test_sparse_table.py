"""Sparse table: O(1) range minimum on a static array, checked against brute force."""

import random

import pytest

from Non_Linear.range_queries.sparse_table import SparseTable


def test_small_example():
    table = SparseTable([4, 6, 1, 5, 7, 3])
    assert table.query(0, 5) == 1
    assert table.query(3, 5) == 3
    assert table.query(4, 4) == 7
    assert len(table) == 6


def test_every_range_against_brute_force():
    rng = random.Random(13)
    for _ in range(60):
        n = rng.randint(1, 40)
        values = [rng.randint(-100, 100) for _ in range(n)]
        table = SparseTable(values)
        for left in range(n):
            for right in range(left, n):
                assert table.query(left, right) == min(values[left:right + 1])


def test_errors():
    table = SparseTable([1, 2, 3])
    with pytest.raises(IndexError):
        table.query(0, 3)
    with pytest.raises(ValueError):
        table.query(2, 1)
