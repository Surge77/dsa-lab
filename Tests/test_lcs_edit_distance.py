"""LCS and edit distance, checked against plain recursive definitions."""

import random
from functools import cache

from Dynamic_Programming.sequence_dp import edit_distance, longest_common_subsequence


def reference(a, b):
    @cache
    def lcs(i, j):
        if i == len(a) or j == len(b):
            return 0
        if a[i] == b[j]:
            return 1 + lcs(i + 1, j + 1)
        return max(lcs(i + 1, j), lcs(i, j + 1))

    @cache
    def edit(i, j):
        if i == len(a):
            return len(b) - j
        if j == len(b):
            return len(a) - i
        if a[i] == b[j]:
            return edit(i + 1, j + 1)
        return 1 + min(edit(i + 1, j + 1), edit(i + 1, j), edit(i, j + 1))

    return lcs(0, 0), edit(0, 0)


def is_subsequence(sub, s):
    it = iter(s)
    return all(c in it for c in sub)


def test_examples():
    assert longest_common_subsequence("abcde", "ace") == "ace"
    assert longest_common_subsequence("abc", "def") == ""
    assert edit_distance("horse", "ros") == 3
    assert edit_distance("intention", "execution") == 5
    assert edit_distance("", "abc") == 3


def test_random_against_recursive_definitions():
    rng = random.Random(73)
    for _ in range(400):
        a = "".join(rng.choice("abc") for _ in range(rng.randint(0, 9)))
        b = "".join(rng.choice("abc") for _ in range(rng.randint(0, 9)))
        lcs_len, dist = reference(a, b)
        common = longest_common_subsequence(a, b)
        assert len(common) == lcs_len
        assert is_subsequence(common, a) and is_subsequence(common, b)
        assert edit_distance(a, b) == dist
