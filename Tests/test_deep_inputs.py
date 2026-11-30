"""
Inputs deeper than Python's recursion limit (about 1000 frames).

Each of these used to raise RecursionError: a BST built from sorted keys is a
5000-node chain, a path graph makes DFS 5000 frames deep, and quick sort with a
last-element pivot recursed once per element on sorted or all-equal input.
"""

import sys

import pytest

from Non_Linear.graphs.directed.directed_graph import DirectedGraph
from Non_Linear.graphs.directed.weighted import (
    directed_weighted_graph_advanced as dw_adv,
)
from Non_Linear.graphs.directed.weighted import (
    directed_weighted_graph_algorithms as dw_alg,
)
from Non_Linear.graphs.directed.weighted.directed_weighted_graph_base import (
    DirectedWeightedGraph,
)
from Non_Linear.graphs.undirected import undirected_graph_algorithms as ug
from Non_Linear.graphs.undirected.undirected_graph_base import Graph
from Non_Linear.graphs.undirected.weighted import (
    undirected_weighted_graph_advanced as uw_adv,
)
from Non_Linear.graphs.undirected.weighted import (
    undirected_weighted_graph_algorithms as uw_alg,
)
from Non_Linear.graphs.undirected.weighted.undirected_weighted_graph_base import (
    UndirectedWeightedGraph,
)
from Non_Linear.trees.bst import BST
from Sorting.efficient.quick_sort import quick_sort
from Sorting.tree_based.tree_sort import tree_sort

N = 5000
assert N > sys.getrecursionlimit()


def items(array):
    return [array.get(i) for i in range(len(array))]


@pytest.fixture(scope="module")
def chain_bst():
    tree = BST()
    for key in range(N):
        tree.insert(key)
    return tree


def test_bst_handles_a_sorted_chain(chain_bst):
    assert chain_bst.inorder() == list(range(N))
    assert chain_bst.preorder() == list(range(N))
    assert chain_bst.postorder() == list(range(N - 1, -1, -1))
    assert chain_bst.height() == N - 1
    assert chain_bst.count_nodes() == N
    assert chain_bst.leaf_count() == 1
    assert chain_bst.sum_nodes() == N * (N - 1) // 2
    assert chain_bst.diameter() == N - 1
    assert not chain_bst.is_balanced()
    assert chain_bst.contains(N - 1) and not chain_bst.contains(N)
    assert chain_bst.search(N // 2).key == N // 2


def test_bst_delete_on_a_chain():
    tree = BST()
    for key in range(N):
        tree.insert(key)
    for key in range(0, N, 2):
        tree.delete(key)
    assert tree.inorder() == list(range(1, N, 2))


@pytest.mark.parametrize("data", [list(range(N)), list(range(N, 0, -1)), [7] * N])
def test_quick_sort_on_sorted_and_equal_input(data):
    assert quick_sort(list(data)) == sorted(data)


@pytest.mark.parametrize("data", [list(range(3000)), [7] * 3000])
def test_tree_sort_on_sorted_and_equal_input(data):
    assert tree_sort(list(data)) == sorted(data)


def path_graph(cls, weighted=False):
    graph = cls(N)
    for u in range(N - 1):
        if weighted:
            graph.add_edge(u, u + 1, 1)
        else:
            graph.add_edge(u, u + 1)
    return graph


def test_undirected_path_graph():
    graph = path_graph(Graph)
    assert items(graph.dfs(0)) == list(range(N))
    assert graph.connected_components() == [list(range(N))]
    assert not ug.cycle_detection(graph)
    assert ug.has_path_dfs(graph, 0, N - 1)
    assert len(ug.find_bridges(graph)) == N - 1
    assert ug.find_articulation_points(graph) == list(range(1, N - 1))
    assert ug.is_eulerian(graph) == "path"
    assert len(ug.find_eulerian_path(graph)) == N


def test_directed_path_graph():
    graph = path_graph(DirectedGraph)
    assert items(graph.dfs(0)) == list(range(N))
    assert not graph.has_cycle()
    assert graph.topological_sort() == list(range(N))
    assert len(graph.connected_components()) == N
    graph.add_edge(N - 1, 0)
    assert graph.has_cycle()
    assert len(graph.connected_components()) == 1


def test_weighted_path_graphs():
    undirected = path_graph(UndirectedWeightedGraph, weighted=True)
    assert items(uw_alg.dfs(undirected, 0)) == list(range(N))
    assert uw_alg.has_path(undirected, 0, N - 1)
    assert len(uw_alg.connected_components(undirected)) == 1
    assert len(uw_adv.find_bridges(undirected)) == N - 1
    assert items(uw_adv.find_articulation_points(undirected)) == list(range(1, N - 1))

    directed = path_graph(DirectedWeightedGraph, weighted=True)
    assert items(dw_alg.dfs(directed, 0)) == list(range(N))
    assert dw_alg.has_path(directed, 0, N - 1)
    assert not dw_alg.has_path(directed, N - 1, 0)
    assert len(dw_alg.connected_components(directed)) == N
    assert not dw_adv.has_cycle(directed)
    assert items(dw_adv.topological_sort(directed)) == list(range(N))
