"""Monotonic deque: sliding window maximum, against brute force."""

import random

import pytest

from Linear.monotonic_deque import sliding_window_max


def test_example():
    assert sliding_window_max([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
    assert sliding_window_max([4, 2], 5) == []
    assert sliding_window_max([], 1) == []


def test_random_against_brute_force():
    rng = random.Random(93)
    for _ in range(500):
        values = [rng.randint(-5, 5) for _ in range(rng.randint(0, 25))]
        k = rng.randint(1, 6)
        expected = [max(values[i:i + k]) for i in range(len(values) - k + 1)]
        assert sliding_window_max(values, k) == expected


def test_invalid_window():
    with pytest.raises(ValueError):
        sliding_window_max([1, 2], 0)
