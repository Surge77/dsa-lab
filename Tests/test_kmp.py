"""KMP and the prefix function, checked against brute force on random strings."""

import random

from Strings.kmp import kmp_search, prefix_function


def brute_matches(text, pattern):
    return [i for i in range(len(text) - len(pattern) + 1) if text[i:i + len(pattern)] == pattern]


def brute_prefix_function(s):
    return [
        max((k for k in range(i + 1) if s[:k] == s[i + 1 - k:i + 1] and k <= i), default=0)
        for i in range(len(s))
    ]


def test_prefix_function_examples():
    assert prefix_function("abcabcd") == [0, 0, 0, 1, 2, 3, 0]
    assert prefix_function("aabaaab") == [0, 1, 0, 1, 2, 2, 3]
    assert prefix_function("") == []


def test_search_examples():
    assert kmp_search("aaab", "aab") == [1]  # needs the pi[k - 1] fallback, not a reset
    assert kmp_search("aaaa", "aa") == [0, 1, 2]  # overlapping matches
    assert kmp_search("abc", "abcd") == []
    assert kmp_search("abc", "") == [0, 1, 2, 3]


def test_random_against_brute_force():
    rng = random.Random(51)
    for _ in range(500):
        text = "".join(rng.choice("ab") for _ in range(rng.randint(0, 30)))
        pattern = "".join(rng.choice("ab") for _ in range(rng.randint(1, 5)))
        assert kmp_search(text, pattern) == brute_matches(text, pattern)
        assert prefix_function(text) == brute_prefix_function(text)


def test_linear_on_a_worst_case_for_naive_search():
    text = "a" * 200_000
    assert len(kmp_search(text, "a" * 1000 + "b")) == 0
