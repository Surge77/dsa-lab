"""Bit tricks, checked against straightforward definitions."""

import random

import pytest

from Bit_Manipulation.bit_tricks import (
    gray_code,
    is_power_of_two,
    lowest_set_bit,
    popcount,
    single_number,
    submasks,
)


def test_against_definitions():
    for x in range(0, 5000):
        assert popcount(x) == bin(x).count("1")
        assert lowest_set_bit(x) == (0 if x == 0 else 1 << (len(bin(x)) - len(bin(x).rstrip("0"))))
        assert is_power_of_two(x) == (x > 0 and bin(x).count("1") == 1)
    assert not is_power_of_two(-4)


def test_submasks_are_exactly_the_subsets():
    for mask in range(0, 256):
        subs = submasks(mask)
        assert subs[0] == mask and subs[-1] == 0
        assert sorted(subs) == [s for s in range(mask + 1) if s & ~mask == 0]


def test_single_number():
    rng = random.Random(91)
    for _ in range(200):
        pairs = [rng.randint(-100, 100) for _ in range(rng.randint(0, 10))]
        lone = rng.randint(-100, 100)
        values = [*pairs, *pairs, lone]
        rng.shuffle(values)
        assert single_number(values) == lone


def test_gray_code_neighbours_differ_by_one_bit():
    for n in range(0, 9):
        codes = gray_code(n)
        assert sorted(codes) == list(range(1 << n))
        if n:
            assert all(popcount(a ^ b) == 1 for a, b in zip(codes, codes[1:] + codes[:1], strict=True))


def test_negative_inputs():
    with pytest.raises(ValueError):
        popcount(-1)
    with pytest.raises(ValueError):
        submasks(-1)
    with pytest.raises(ValueError):
        gray_code(-1)
