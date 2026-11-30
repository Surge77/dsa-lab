"""Z-function and Z-based search, checked against brute force on random strings."""

import random

import pytest

from Strings.z_function import z_function, z_search


def brute_z(s):
    z = []
    for i in range(len(s)):
        k = 0
        while i + k < len(s) and s[k] == s[i + k]:
            k += 1
        z.append(k)
    return z


def test_examples():
    assert z_function("aaabaab") == [7, 2, 1, 0, 2, 1, 0]
    assert z_function("") == []
    assert z_search("abababa", "aba") == [0, 2, 4]
    assert z_search("abc", "") == [0, 1, 2, 3]
    assert z_search("ab", "abc") == []


def test_separator_must_not_occur():
    with pytest.raises(ValueError):
        z_search("a#b", "b", separator="#")


def test_random_against_brute_force():
    rng = random.Random(52)
    for _ in range(500):
        s = "".join(rng.choice("abc") for _ in range(rng.randint(0, 30)))
        assert z_function(s) == brute_z(s)
        pattern = "".join(rng.choice("ab") for _ in range(rng.randint(1, 4)))
        expected = [i for i in range(len(s) - len(pattern) + 1) if s.startswith(pattern, i)]
        assert z_search(s, pattern) == expected


def test_linear_on_a_long_run():
    n = 200_000
    assert z_function("a" * n)[1] == n - 1
