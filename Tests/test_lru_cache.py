"""LRU cache, checked against a list kept in recency order."""

import random

import pytest

from Hash.lru_cache import LRUCache


def test_leetcode_146_example():
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1
    assert cache.put(3, 3) == (2, 2)  # 2 is least recently used
    assert cache.get(2) is None
    assert cache.put(4, 4) == (1, 1)
    assert cache.get(1, -1) == -1
    assert cache.get(3) == 3
    assert cache.get(4) == 4


def test_update_moves_to_front_without_evicting():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    assert cache.put("a", 10) is None
    assert cache.put("c", 3) == ("b", 2)
    assert cache.keys() == ["c", "a"]


def test_remove_and_membership():
    cache = LRUCache(3)
    cache.put(1, "x")
    assert 1 in cache
    assert cache.remove(1) == "x"
    assert 1 not in cache and len(cache) == 0
    with pytest.raises(KeyError):
        cache.remove(1)


@pytest.mark.parametrize("capacity", [0, -1, 1.5, True])
def test_invalid_capacity(capacity):
    with pytest.raises(ValueError):
        LRUCache(capacity)


def test_random_against_reference():
    rng = random.Random(41)
    for _ in range(300):
        capacity = rng.randint(1, 5)
        cache, order = LRUCache(capacity), []  # order: (key, value), most recent last
        for _ in range(60):
            key = rng.randint(0, 8)
            roll = rng.random()
            if roll < 0.5:
                value = rng.randint(0, 99)
                existed = any(k == key for k, _ in order)
                order = [p for p in order if p[0] != key] + [(key, value)]
                expected = order.pop(0) if len(order) > capacity else None
                assert cache.put(key, value) == (None if existed else expected)
            elif roll < 0.85:
                hit = next((v for k, v in order if k == key), None)
                if hit is not None:
                    order = [p for p in order if p[0] != key] + [(key, hit)]
                assert cache.get(key) == hit
            elif any(k == key for k, _ in order):
                order = [p for p in order if p[0] != key]
                cache.remove(key)
            assert len(cache) == len(order)
            assert cache.keys() == [k for k, _ in reversed(order)]
