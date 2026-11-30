"""Bipartite check and two-colouring, checked against trying every colouring."""

import random

import pytest

from Non_Linear.graphs.directed.directed_graph import DirectedGraph
from Non_Linear.graphs.undirected.bipartite import is_bipartite, two_coloring
from Non_Linear.graphs.undirected.undirected_graph_base import Graph
from Tests.graph_brute import two_colourable


def build(n, edges):
    graph = Graph(n)
    for u, v in edges:
        graph.add_edge(u, v)
    return graph


def test_even_and_odd_cycles():
    square = build(4, [(0, 1), (1, 2), (2, 3), (3, 0)])
    assert is_bipartite(square)
    assert two_coloring(square) == [0, 1, 0, 1]
    triangle = build(3, [(0, 1), (1, 2), (2, 0)])
    assert not is_bipartite(triangle)
    assert two_coloring(triangle) is None


def test_every_component_starts_at_colour_zero():
    colours = two_coloring(build(5, [(1, 2), (3, 4)]))
    assert colours == [0, 0, 1, 0, 1]


def test_rejects_directed_graph():
    with pytest.raises(TypeError):
        two_coloring(DirectedGraph(2))  # type: ignore[arg-type]


def test_random_against_brute_force():
    rng = random.Random(23)
    for _ in range(300):
        n = rng.randint(1, 9)
        edges = (
            {tuple(sorted(rng.sample(range(n), 2))) for _ in range(rng.randint(0, 12))}
            if n > 1 else set()
        )
        graph = build(n, edges)
        expected = two_colourable(n, edges)
        colours = two_coloring(graph)
        assert is_bipartite(graph) == expected
        assert (colours is not None) == expected
        if colours is not None:
            assert all(colours[u] != colours[v] for u, v in edges)
