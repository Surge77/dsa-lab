"""
Directed graph algorithms checked against brute-force references on random graphs.

The hand-written tests in test_directed_graph.py and test_weighted_graphs.py pin a
few known answers. These tests instead compare every algorithm with an obviously
correct (and slow) reference on a few hundred small random graphs, which is how
the Floyd-Warshall self-loop bug was found.
"""

import itertools
import random
from typing import Any

import pytest

from Non_Linear.graphs.directed.directed_graph import DirectedGraph
from Non_Linear.graphs.directed.weighted import (
    directed_weighted_graph_algorithms as alg,
)
from Non_Linear.graphs.directed.weighted.directed_weighted_graph_base import (
    DirectedWeightedGraph,
)
from Non_Linear.graphs.directed.weighted.directed_weighted_graph_matrix import (
    DirectedWeightedGraphMatrix,
)

INF = float("inf")
SEEDS = range(300)


def plain(value) -> Any:
    """Array (possibly nested) -> list, for comparisons."""
    if isinstance(value, (list, tuple)):
        return [plain(v) for v in value]
    if hasattr(value, "get") and hasattr(value, "__len__"):
        return [plain(value.get(i)) for i in range(len(value))]
    return value


def random_graph(seed, max_n=7, max_edges=12):
    rng = random.Random(seed)
    n = rng.randint(1, max_n)
    edges = {(rng.randrange(n), rng.randrange(n)) for _ in range(rng.randint(0, max_edges))}
    return rng, n, sorted(edges)


def reachable(edges, start):
    seen, stack = {start}, [start]
    while stack:
        u = stack.pop()
        for a, b in edges:
            if a == u and b not in seen:
                seen.add(b)
                stack.append(b)
    return seen


def all_pairs(n, weights):
    dist = [[0 if i == j else INF for j in range(n)] for i in range(n)]
    for (u, v), w in weights.items():
        dist[u][v] = min(dist[u][v], w)
    for k, i, j in itertools.product(range(n), repeat=3):
        dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
    return dist


def build(n, edges):
    graph = DirectedGraph(n)
    for u, v in edges:
        graph.add_edge(u, v)
    return graph


@pytest.mark.parametrize("seed", SEEDS)
def test_cycles_topological_order_and_reachability(seed):
    _, n, edges = random_graph(seed)
    graph = build(n, edges)
    cyclic = any(u in reachable(edges, v) for u, v in edges)
    assert graph.has_cycle() == cyclic
    if cyclic:
        with pytest.raises(ValueError):
            graph.topological_sort()
    else:
        order = list(graph.topological_sort())
        position = {v: i for i, v in enumerate(order)}
        assert sorted(order) == list(range(n))
        assert all(position[u] < position[v] for u, v in edges)
    for u, v in itertools.product(range(n), repeat=2):
        assert graph.has_path(u, v) == (v in reachable(edges, u))


@pytest.mark.parametrize("seed", SEEDS)
def test_strongly_connected_components(seed):
    _, n, edges = random_graph(seed)
    expected = sorted({
        tuple(sorted(v for v in range(n) if v in reachable(edges, u) and u in reachable(edges, v)))
        for u in range(n)
    })
    assert sorted(tuple(sorted(c)) for c in build(n, edges).connected_components()) == expected
    weighted = DirectedWeightedGraph(n)
    for u, v in edges:
        weighted.add_edge(u, v, 1)
    assert sorted(tuple(sorted(c)) for c in plain(alg.connected_components(weighted))) == expected


@pytest.mark.parametrize("seed", SEEDS)
def test_traversals_visit_exactly_the_reachable_vertices(seed):
    rng, n, edges = random_graph(seed)
    start = rng.randrange(n)
    graph = build(n, edges)
    bfs, dfs = plain(graph.bfs(start)), plain(graph.dfs(start))
    assert sorted(bfs) == sorted(dfs) == sorted(reachable(edges, start))
    assert bfs[0] == dfs[0] == start
    depth = {start: 0}
    for u in bfs:  # BFS never visits a vertex before one that is closer to the start
        for a, b in edges:
            if a == u and b not in depth:
                depth[b] = depth[u] + 1
    assert [depth[v] for v in bfs] == sorted(depth[v] for v in bfs)


@pytest.mark.parametrize("seed", SEEDS)
def test_shortest_paths(seed):
    rng, n, edges = random_graph(seed)
    negative = seed % 2 == 1
    weights = {e: rng.randint(-3 if negative else 0, 9) for e in edges}
    graph = DirectedWeightedGraph(n)
    for (u, v), w in weights.items():
        graph.add_edge(u, v, w)
    expected = all_pairs(n, weights)
    start = rng.randrange(n)
    negative_cycle_reachable = any(expected[start][v] < INF and expected[v][v] < 0 for v in range(n))
    distances, flag = alg.bellman_ford(graph, start)
    assert flag == negative_cycle_reachable
    if not flag:
        assert plain(distances) == expected[start]
    if not any(expected[v][v] < 0 for v in range(n)):
        assert plain(alg.floyd_warshall(graph)) == expected
        if not negative:
            assert plain(alg.dijkstra(graph, start)) == expected[start]


def test_floyd_warshall_keeps_zero_on_the_diagonal_with_a_positive_self_loop():
    graph = DirectedWeightedGraph(3)
    graph.add_edge(0, 0, 5)
    graph.add_edge(1, 2, 1)
    assert plain(alg.floyd_warshall(graph)) == [[0, INF, INF], [INF, 0, 1], [INF, INF, 0]]


@pytest.mark.parametrize("seed", SEEDS)
def test_weighted_traversals_and_reachability(seed):
    rng, n, edges = random_graph(seed)
    graph = DirectedWeightedGraph(n)
    for u, v in edges:
        graph.add_edge(u, v, rng.randint(1, 9))
    start = rng.randrange(n)
    for traversal in (alg.bfs, alg.dfs):
        order = plain(traversal(graph, start))
        assert order[0] == start and sorted(order) == sorted(reachable(edges, start))
    for u, v in itertools.product(range(n), repeat=2):
        assert alg.has_path(graph, u, v) == (v in reachable(edges, u))


@pytest.mark.parametrize("seed", SEEDS)
def test_adjacency_matrix_matches_adjacency_lists(seed):
    rng, n, edges = random_graph(seed)
    edges = [(u, v) for u, v in edges if u != v]  # the matrix keeps 0 on its diagonal
    weights = {e: rng.randint(1, 9) for e in edges}
    lists, matrix = DirectedWeightedGraph(n), DirectedWeightedGraphMatrix(n)
    for (u, v), w in weights.items():
        lists.add_edge(u, v, w)
        matrix.add_edge(u, v, w)
    for u in range(n):
        assert sorted(matrix.neighbors(u)) == sorted(lists.neighbors(u))
    assert sorted(matrix.edges()) == sorted((u, v, w) for (u, v), w in weights.items())
    assert matrix.edge_count() == lists.edge_count() == len(weights)
    for u, v in edges[::2]:
        matrix.remove_edge(u, v)
        assert not matrix.has_edge(u, v)
    assert matrix.edge_count() == len(edges) - len(edges[::2])
