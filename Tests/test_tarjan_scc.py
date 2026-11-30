"""Tarjan's strongly connected components, checked against brute-force reachability."""

import random

import pytest

from Non_Linear.graphs.directed.directed_graph import DirectedGraph
from Non_Linear.graphs.directed.ordering import tarjan_scc
from Non_Linear.graphs.undirected.undirected_graph_base import Graph
from Tests.graph_brute import sccs


def build(n, edges):
    graph = DirectedGraph(n)
    for u, v in edges:
        graph.add_edge(u, v)
    return graph


def as_sets(components):
    return {frozenset(c) for c in components}


def test_small_example():
    edges = [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 3), (5, 5)]
    assert as_sets(tarjan_scc(build(6, edges))) == {
        frozenset({0, 1, 2}), frozenset({3, 4}), frozenset({5})
    }


def test_components_come_out_in_reverse_topological_order():
    # 0 -> 1 -> 2 as a chain of singleton components: sinks come out first.
    assert tarjan_scc(build(3, [(0, 1), (1, 2)])) == [[2], [1], [0]]


def test_rejects_undirected_graph():
    with pytest.raises(TypeError):
        tarjan_scc(Graph(2))  # type: ignore[arg-type]


def test_long_cycle_beyond_recursion_limit():
    n = 5000
    edges = [(i, (i + 1) % n) for i in range(n)]
    assert as_sets(tarjan_scc(build(n, edges))) == {frozenset(range(n))}


def test_random_against_brute_force():
    rng = random.Random(22)
    for _ in range(300):
        n = rng.randint(1, 9)
        edges = {(rng.randrange(n), rng.randrange(n)) for _ in range(rng.randint(0, 15))}
        components = tarjan_scc(build(n, edges))
        assert sum(len(c) for c in components) == n
        assert as_sets(components) == sccs(n, edges)
