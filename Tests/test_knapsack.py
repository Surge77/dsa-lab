"""0/1 and unbounded knapsack, checked against exhaustive search."""

import itertools
import random

import pytest

from Dynamic_Programming.knapsack import unbounded_knapsack, zero_one_knapsack


def brute_zero_one(weights, values, capacity):
    best = 0
    for picks in itertools.product([0, 1], repeat=len(weights)):
        if sum(w * p for w, p in zip(weights, picks, strict=True)) <= capacity:
            best = max(best, sum(v * p for v, p in zip(values, picks, strict=True)))
    return best


def brute_unbounded(weights, values, capacity):
    best = [0] * (capacity + 1)  # independent recurrence: try every last item
    for c in range(capacity + 1):
        for w, v in zip(weights, values, strict=True):
            if 0 < w <= c:
                best[c] = max(best[c], best[c - w] + v)
    return best[capacity]


def test_examples():
    assert zero_one_knapsack([1, 3, 4, 5], [1, 4, 5, 7], 7) == 9
    assert unbounded_knapsack([1, 3, 4, 5], [1, 4, 5, 7], 7) == 9
    assert unbounded_knapsack([2], [3], 7) == 9
    assert zero_one_knapsack([2], [3], 7) == 3
    assert zero_one_knapsack([], [], 5) == 0


def test_random_against_brute_force():
    rng = random.Random(71)
    for _ in range(300):
        n = rng.randint(0, 8)
        weights = [rng.randint(1, 10) for _ in range(n)]
        values = [rng.randint(0, 20) for _ in range(n)]
        capacity = rng.randint(0, 30)
        assert zero_one_knapsack(weights, values, capacity) == brute_zero_one(weights, values, capacity)
        # the unbounded answer is the 0/1 answer with each item copied capacity // w times
        copies_w = [w for w in weights for _ in range(capacity // w)]
        copies_v = [v for w, v in zip(weights, values, strict=True) for _ in range(capacity // w)]
        expected = brute_unbounded(weights, values, capacity)
        assert unbounded_knapsack(weights, values, capacity) == expected
        if len(copies_w) <= 12:
            assert expected == brute_zero_one(copies_w, copies_v, capacity)


def test_errors():
    with pytest.raises(ValueError):
        zero_one_knapsack([1], [1, 2], 3)
    with pytest.raises(ValueError):
        zero_one_knapsack([1], [1], -1)
    with pytest.raises(ValueError):
        zero_one_knapsack([-1], [1], 3)
    with pytest.raises(ValueError):
        unbounded_knapsack([0], [5], 3)
