"""Monotonic stack: next greater element and largest rectangle, against brute force."""

import random

from Linear.monotonic_stack import largest_rectangle_in_histogram, next_greater


def brute_next_greater(values):
    return [
        next((j for j in range(i + 1, len(values)) if values[j] > values[i]), -1)
        for i in range(len(values))
    ]


def brute_rectangle(heights):
    return max(
        (min(heights[i:j + 1]) * (j - i + 1) for i in range(len(heights)) for j in range(i, len(heights))),
        default=0,
    )


def test_examples():
    assert next_greater([2, 1, 2, 4, 3]) == [3, 2, 3, -1, -1]
    assert largest_rectangle_in_histogram([2, 1, 5, 6, 2, 3]) == 10
    assert largest_rectangle_in_histogram([]) == 0


def test_random_against_brute_force():
    rng = random.Random(92)
    for _ in range(500):
        values = [rng.randint(0, 8) for _ in range(rng.randint(0, 20))]
        assert next_greater(values) == brute_next_greater(values)
        assert largest_rectangle_in_histogram(values) == brute_rectangle(values)


def test_linear_on_a_long_decreasing_run():
    values = list(range(100_000, 0, -1))
    assert next_greater(values) == [-1] * len(values)
