"""
Undirected weighted graph algorithms checked against brute-force references on random graphs.

Brute force here means enumerating every cut, every spanning tree, or every
removed edge or vertex, which is only affordable because the graphs have at most
six vertices. That is enough to expose index and bookkeeping mistakes such as the
old Stoer-Wagner implementation, which returned 3 for a graph whose minimum cut is 6.
"""

import itertools
import random
from typing import Any

import pytest

from Non_Linear.graphs.undirected.undirected_graph_base import Graph
from Non_Linear.graphs.undirected.weighted import (
    undirected_weighted_graph_advanced as adv,
)
from Non_Linear.graphs.undirected.weighted import (
    undirected_weighted_graph_algorithms as alg,
)
from Non_Linear.graphs.undirected.weighted import undirected_weighted_graph_mst as mst
from Non_Linear.graphs.undirected.weighted.undirected_weighted_graph_base import (
    UndirectedWeightedGraph,
)

INF = float("inf")
SEEDS = range(250)


def plain(value) -> Any:
    if isinstance(value, (list, tuple)):
        return [plain(v) for v in value]
    if hasattr(value, "get") and hasattr(value, "__len__"):
        return [plain(value.get(i)) for i in range(len(value))]
    return value


def random_graph(seed):
    rng = random.Random(seed)
    n = rng.randint(1, 6)
    weights = {}
    for _ in range(rng.randint(0, 10)):
        if n > 1:
            u, v = sorted(rng.sample(range(n), 2))
            weights.setdefault((u, v), rng.randint(1, 9))
    graph = UndirectedWeightedGraph(n)
    for (u, v), w in weights.items():
        graph.add_edge(u, v, w)
    return rng, n, weights, graph


def components(n, edges, removed_vertex=None):
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x

    for u, v in edges:
        if removed_vertex not in (u, v):
            parent[find(u)] = find(v)
    return len({find(x) for x in range(n) if x != removed_vertex})


@pytest.mark.parametrize("seed", SEEDS)
def test_bridges_and_articulation_points(seed):
    _, n, weights, graph = random_graph(seed)
    edges = list(weights)
    base = components(n, edges)
    bridges = sorted(e for e in edges if components(n, [x for x in edges if x != e]) > base)
    assert sorted(tuple(sorted(b)) for b in plain(adv.find_bridges(graph))) == bridges
    isolated = {x for x in range(n) if all(x not in e for e in edges)}
    cut_vertices = sorted(x for x in range(n) if x not in isolated and components(n, edges, x) > base)
    assert sorted(plain(adv.find_articulation_points(graph))) == cut_vertices


@pytest.mark.parametrize("seed", SEEDS)
def test_minimum_cut_and_spanning_trees(seed):
    _, n, weights, graph = random_graph(seed)
    edges = list(weights)
    if n < 2:
        assert adv.minimum_cut(graph) == 0
        return
    best_cut = min(sum(w for (u, v), w in weights.items() if (u in side) != (v in side))
                   for k in range(1, n) for side in map(set, itertools.combinations(range(n), k)))
    assert adv.minimum_cut(graph) == best_cut
    if components(n, edges) == 1:
        best_tree = min(sum(weights[e] for e in tree) for tree in itertools.combinations(edges, n - 1)
                        if components(n, list(tree)) == 1)
        assert mst.kruskal_mst(graph)[1] == best_tree
        assert mst.prim_mst(graph)[1] == best_tree


@pytest.mark.parametrize("seed", SEEDS)
def test_shortest_paths(seed):
    rng, n, weights, graph = random_graph(seed)
    expected = [[0 if i == j else INF for j in range(n)] for i in range(n)]
    for (u, v), w in weights.items():
        expected[u][v] = expected[v][u] = w
    for k, i, j in itertools.product(range(n), repeat=3):
        expected[i][j] = min(expected[i][j], expected[i][k] + expected[k][j])
    start = rng.randrange(n)
    assert plain(alg.dijkstra(graph, start)) == expected[start]
    assert plain(alg.bellman_ford(graph, start)[0]) == expected[start]
    assert plain(alg.floyd_warshall(graph)) == expected


def test_minimum_cut_regression():
    graph = UndirectedWeightedGraph(4)
    for u, v, w in [(1, 3, 9), (0, 1, 9), (2, 3, 3), (0, 2, 2), (1, 2, 1)]:
        graph.add_edge(u, v, w)
    assert adv.minimum_cut(graph) == 6  # vertex 2 alone: 3 + 2 + 1


def test_minimum_cut_rejects_negative_weights():
    graph = UndirectedWeightedGraph(3)
    graph.add_edge(0, 1, 2)
    graph.add_edge(1, 2, -1)
    with pytest.raises(ValueError, match="non-negative"):
        adv.minimum_cut(graph)


def test_re_adding_an_edge_with_another_weight_is_ignored():
    graph = UndirectedWeightedGraph(2)
    graph.add_edge(0, 1, 5)
    graph.add_edge(0, 1, 2)
    assert graph.edge_count() == 1
    assert plain(alg.floyd_warshall(graph)) == [[0, 5], [5, 0]]


def test_unweighted_bfs_levels_and_traversal_orders():
    graph = Graph(6)
    for u, v in [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4)]:
        graph.add_edge(u, v)
    levels = [sorted(level) for level in plain(graph.bfs_levels(0))]
    assert levels == [[0], [1, 2], [3], [4]]
    assert plain(graph.bfs(0))[0] == 0 and sorted(plain(graph.bfs(0))) == [0, 1, 2, 3, 4]
    assert plain(graph.dfs(0))[0] == 0 and sorted(plain(graph.dfs(0))) == [0, 1, 2, 3, 4]
