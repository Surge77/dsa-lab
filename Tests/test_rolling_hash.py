"""Rolling hash and Rabin-Karp, checked against direct comparison on random strings."""

import random

import pytest

from Strings.rolling_hash import RollingHash, rabin_karp


def test_equal_substrings_hash_equal():
    h = RollingHash("abcabcab")
    assert h.substring_hash(0, 3) == h.substring_hash(3, 6)
    assert h.substring_hash(0, 2) == h.substring_hash(6, 8)
    assert h.substring_hash(0, 3) != h.substring_hash(1, 4)
    assert h.substring_hash(2, 2) == 0  # empty substring
    assert len(h) == 8


def test_hash_matches_a_fresh_hash_of_the_substring():
    rng = random.Random(61)
    s = "".join(rng.choice("xyz") for _ in range(60))
    h = RollingHash(s)
    for _ in range(300):
        left = rng.randrange(len(s) + 1)
        right = rng.randrange(left, len(s) + 1)
        assert h.substring_hash(left, right) == RollingHash(s[left:right]).substring_hash(0, right - left)


def test_no_collisions_among_distinct_substrings():
    rng = random.Random(62)
    s = "".join(rng.choice("ab") for _ in range(200))
    h = RollingHash(s)
    seen = {}
    for length in range(1, 12):
        for i in range(len(s) - length + 1):
            seen.setdefault(h.substring_hash(i, i + length), set()).add(s[i:i + length])
    assert all(len(group) == 1 for group in seen.values())


def test_bounds():
    h = RollingHash("abc")
    with pytest.raises(IndexError):
        h.substring_hash(2, 1)
    with pytest.raises(IndexError):
        h.substring_hash(0, 4)


def test_rabin_karp_against_brute_force():
    rng = random.Random(63)
    assert rabin_karp("aaaa", "aa") == [0, 1, 2]
    assert rabin_karp("abc", "") == [0, 1, 2, 3]
    assert rabin_karp("ab", "abc") == []
    for _ in range(400):
        text = "".join(rng.choice("ab") for _ in range(rng.randint(0, 30)))
        pattern = "".join(rng.choice("ab") for _ in range(rng.randint(1, 4)))
        expected = [i for i in range(len(text) - len(pattern) + 1) if text.startswith(pattern, i)]
        assert rabin_karp(text, pattern) == expected


def test_rabin_karp_survives_a_tiny_modulus(monkeypatch):
    """With mod 7 almost every window collides; the character check must reject them."""
    import Strings.rolling_hash as module

    monkeypatch.setattr(module, "MOD", 7)
    monkeypatch.setattr(module.RollingHash.__init__, "__defaults__", (module.BASE, 7))
    assert rabin_karp("abcdefgabc", "abc") == [0, 7]
