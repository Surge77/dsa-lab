"""0-1 BFS, checked against Bellman-Ford style relaxation."""

import random

import pytest

from Non_Linear.graphs.zero_one_bfs import INF, zero_one_bfs


def reference(n, edges, source):
    dist = [INF] * n
    dist[source] = 0
    for _ in range(n):
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
    return dist


def test_example():
    edges = [(0, 1, 1), (0, 2, 0), (2, 1, 0), (1, 3, 1), (2, 3, 1)]
    assert zero_one_bfs(4, edges, 0) == [0, 0, 0, 1]
    assert zero_one_bfs(2, [], 0) == [0, INF]


def test_random_against_relaxation():
    rng = random.Random(96)
    for _ in range(300):
        n = rng.randint(1, 12)
        edges = [
            (rng.randrange(n), rng.randrange(n), rng.randint(0, 1))
            for _ in range(rng.randint(0, 30))
        ]
        source = rng.randrange(n)
        assert zero_one_bfs(n, edges, source) == reference(n, edges, source)


def test_errors():
    with pytest.raises(ValueError):
        zero_one_bfs(2, [(0, 1, 2)], 0)
    with pytest.raises(ValueError):
        zero_one_bfs(2, [(0, 5, 1)], 0)
    with pytest.raises(ValueError):
        zero_one_bfs(2, [], 3)
