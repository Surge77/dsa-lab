"""Kahn's topological sort, checked against brute-force reachability on random graphs."""

import random

import pytest

from Non_Linear.graphs.directed.directed_graph import DirectedGraph
from Non_Linear.graphs.directed.ordering import kahn_topological_sort
from Non_Linear.graphs.undirected.undirected_graph_base import Graph
from Tests.graph_brute import has_cycle


def build(n, edges):
    graph = DirectedGraph(n)
    for u, v in edges:
        graph.add_edge(u, v)
    return graph


def test_small_dag():
    edges = [(5, 2), (5, 0), (4, 0), (4, 1), (2, 3), (3, 1)]
    order = kahn_topological_sort(build(6, edges))
    position = {v: i for i, v in enumerate(order)}
    assert sorted(order) == list(range(6))
    assert all(position[u] < position[v] for u, v in edges)


def test_cycle_and_self_loop_raise():
    with pytest.raises(ValueError):
        kahn_topological_sort(build(3, [(0, 1), (1, 2), (2, 0)]))
    with pytest.raises(ValueError):
        kahn_topological_sort(build(1, [(0, 0)]))


def test_rejects_undirected_graph():
    with pytest.raises(TypeError):
        kahn_topological_sort(Graph(2))  # type: ignore[arg-type]


def test_long_chain():
    n = 5000
    order = kahn_topological_sort(build(n, [(i, i + 1) for i in range(n - 1)]))
    assert order == list(range(n))


def test_random_against_brute_force():
    rng = random.Random(21)
    for _ in range(300):
        n = rng.randint(1, 9)
        edges = {(rng.randrange(n), rng.randrange(n)) for _ in range(rng.randint(0, 15))}
        graph = build(n, edges)
        if has_cycle(n, edges):
            with pytest.raises(ValueError):
                kahn_topological_sort(graph)
            continue
        order = kahn_topological_sort(graph)
        position = {v: i for i, v in enumerate(order)}
        assert sorted(order) == list(range(n))
        assert all(position[u] < position[v] for u, v in edges)
